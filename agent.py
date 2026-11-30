"""Run the Y654 Gemini-powered repository developer agent."""

from __future__ import annotations

import json
import os
import re
import time
from pathlib import Path
from typing import Any

from google import genai
from google.genai import types

EXCLUDED_PARTS = {
    ".git",
    ".github",
    ".venv",
    "venv",
    "node_modules",
    "dist",
    "build",
}
SUPPORTED_SUFFIXES = {
    ".css",
    ".html",
    ".js",
    ".jsx",
    ".json",
    ".md",
    ".py",
    ".ts",
    ".tsx",
    ".yml",
    ".yaml",
}
TRANSIENT_STATUS_CODES = {429, 500, 502, 503, 504}
MAX_ATTEMPTS = 4


def collect_project_files(root: Path, max_chars: int = 100_000) -> list[dict[str, str]]:
    """Collect a bounded set of text source files without reading secrets."""
    files: list[dict[str, str]] = []
    total_chars = 0

    for path in sorted(root.rglob("*")):
        if not path.is_file() or any(part in EXCLUDED_PARTS for part in path.parts):
            continue
        if path.suffix.lower() not in SUPPORTED_SUFFIXES:
            continue
        if path.name.startswith(".env") or path.suffix.lower() in {".pem", ".key"}:
            continue

        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue

        if total_chars + len(content) > max_chars:
            break
        files.append({"path": path.relative_to(root).as_posix(), "content": content})
        total_chars += len(content)

    return files


def validate_edit_path(name: str, root: Path) -> Path:
    """Resolve an edit path and reject paths outside the checkout or protected files."""
    relative = Path(name)
    protected_parts = {".git", ".github"}
    if (
        not name
        or relative.is_absolute()
        or ".." in relative.parts
        or any(part in protected_parts for part in relative.parts)
        or relative.parts[:2] == ("github", "workflows")
        or relative.name.startswith(".env")
    ):
        raise ValueError(f"Unsafe or invalid file change: {name}")

    checkout = root.resolve()
    destination = (checkout / relative).resolve()
    if not destination.is_relative_to(checkout):
        raise ValueError(f"Unsafe or invalid file change: {name}")
    return destination


def _status_code(error: Exception) -> int | None:
    code = getattr(error, "status_code", None) or getattr(error, "code", None)
    if isinstance(code, int):
        return code
    match = re.search(r"\b(429|500|502|503|504)\b", str(error))
    return int(match.group(1)) if match else None


def request_changes(client: Any, model: str, prompt: str) -> Any:
    """Call Gemini with bounded exponential backoff for transient service errors."""
    for attempt in range(MAX_ATTEMPTS):
        try:
            return client.models.generate_content(
                model=model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.2,
                ),
            )
        except Exception as error:
            if _status_code(error) not in TRANSIENT_STATUS_CODES or attempt == MAX_ATTEMPTS - 1:
                raise
            delay = 2**attempt
            print(
                f"Gemini returned a temporary service error; retrying "
                f"in {delay} seconds (attempt {attempt + 2}/{MAX_ATTEMPTS})."
            )
            time.sleep(delay)

    raise RuntimeError("Gemini request ended without a response")


def apply_edits(edits: list[dict[str, Any]], root: Path) -> list[str]:
    """Validate and write Gemini-proposed edits inside the repository checkout."""
    if not isinstance(edits, list) or not edits:
        raise RuntimeError("Gemini returned no file changes")

    changed: list[str] = []
    for edit in edits:
        if not isinstance(edit, dict):
            raise RuntimeError("Invalid file change")
        name = edit.get("path", "")
        content = edit.get("content")
        if not isinstance(name, str) or not isinstance(content, str) or len(content) > 200_000:
            raise RuntimeError("Invalid file change")

        destination = validate_edit_path(name, root)
        if destination.exists() and not destination.is_file():
            raise RuntimeError(f"Target is not a file: {name}")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content, encoding="utf-8")
        changed.append(name)

    return changed


def main() -> None:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise SystemExit(
            "GEMINI_API_KEY is missing. Add it under Settings → Secrets and variables "
            "→ Actions, then rerun this workflow."
        )

    task = os.environ.get("TASK", "").strip()
    if not task:
        raise SystemExit("The workflow input 'task' must not be empty.")

    root = Path.cwd()
    files = collect_project_files(root)
    prompt = f"""You are the senior AI developer for the Y654 gaming platform.

USER TASK:
{task}

EXISTING PROJECT FILES:
{json.dumps(files, ensure_ascii=False)}

RULES:
1. Preserve the existing project structure and never delete existing files.
2. Never modify GitHub workflows or secrets.
3. Do not add real-money gambling, deposits, withdrawals, or cash-out features; use virtual points only.
4. Return complete file contents, not partial snippets.
5. Return only files that need to be created or updated.
6. Do not include Markdown fences or invent existing backend services.

Return JSON with this exact structure:
{{"summary":"Short description","edits":[{{"path":"relative/file/path","content":"complete file content"}}]}}
"""

    client = genai.Client(api_key=api_key)
    response = request_changes(
        client,
        os.environ.get("GEMINI_MODEL", "gemini-3.8-flash"),
        prompt,
    )
    if not response.text:
        raise RuntimeError("Gemini returned an empty response")
    result = json.loads(response.text)
    if not isinstance(result, dict):
        raise RuntimeError("Gemini returned an invalid response")

    changed = apply_edits(result.get("edits", []), root)
    print("Gemini report:", result.get("summary", "Changes created"))
    print("Updated files:")
    for name in changed:
        print("-", name)


if __name__ == "__main__":
    main()
