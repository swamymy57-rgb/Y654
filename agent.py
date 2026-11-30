import os
import json
from pathlib import Path
from google import genai
from google.genai import types

if not os.environ.get("GEMINI_API_KEY"):
    raise RuntimeError("GEMINI_API_KEY secret is missing")

root = Path(".")
excluded = {
    ".git", ".github", "node_modules",
    ".venv", "venv", "dist", "build"
}

files = []
total = 0

for path in sorted(root.rglob("*")):
    if not path.is_file():
        continue
    if any(part in excluded for part in path.parts):
        continue
    if path.suffix.lower() not in {
        ".html", ".css", ".js", ".jsx",
        ".ts", ".tsx", ".json", ".py",
        ".md", ".yml", ".yaml"
    }:
        continue
    if path.name in {".env", ".env.local"}:
        continue

    try:
        content = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        continue

    if total + len(content) > 100000:
        break

    files.append({
        "path": path.as_posix(),
        "content": content
    })
    total += len(content)

prompt = f"""
You are the senior AI developer for the Y654 gaming platform.

USER TASK:
{os.environ['TASK']}

EXISTING PROJECT FILES:
{json.dumps(files, ensure_ascii=False)}

RULES:
1. Preserve the existing project structure.
2. Never delete existing files.
3. Never modify GitHub workflows or secrets.
4. Do not add real-money gambling, deposits,
   withdrawals or cash-out features.
5. Use virtual points only.
6. Write complete file contents, not partial snippets.
7. Only return files that need to be created or updated.
8. Do not include Markdown fences.
9. Do not invent existing backend services.

Return JSON with this exact structure:
{{
  "summary": "Short description",
  "edits": [
    {{
      "path": "relative/file/path",
      "content": "complete file content"
    }}
  ]
}}
"""

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

response = client.models.generate_content(
    model=os.environ["GEMINI_MODEL"],
    contents=prompt,
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        temperature=0.2
    )
)

result = json.loads(response.text)

edits = result.get("edits", [])
if not isinstance(edits, list) or not edits:
    raise RuntimeError("Gemini returned no file changes")

changed = []

for edit in edits:
    name = edit.get("path", "")
    content = edit.get("content")

    if not isinstance(name, str):
        raise RuntimeError("Invalid file path")

    path = Path(name)

    if (
        not name
        or path.is_absolute()
        or ".." in path.parts
        or ".github" in path.parts
        or ".git" in path.parts
        or path.name.startswith(".env")
        or not isinstance(content, str)
        or len(content) > 200000
    ):
        raise RuntimeError(
            f"Unsafe or invalid file change: {name}"
        )

    if path.exists() and not path.is_file():
        raise RuntimeError("Target is not a file")

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    changed.append(name)

print("Gemini report:", result.get("summary", "Changes created"))
print("Updated files:")
for name in changed:
    print("-", name)
