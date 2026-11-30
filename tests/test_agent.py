from pathlib import Path

import pytest

from agent import apply_edits, collect_project_files, validate_edit_path


def test_validate_edit_path_allows_repository_file(tmp_path: Path) -> None:
    assert validate_edit_path("src/example.py", tmp_path) == tmp_path.resolve() / "src/example.py"


@pytest.mark.parametrize(
    "name",
    ["../outside.txt", ".github/workflows/agent.yml", "github/workflows/agent.yml", ".env.local"],
)
def test_validate_edit_path_rejects_protected_paths(tmp_path: Path, name: str) -> None:
    with pytest.raises(ValueError, match="Unsafe or invalid"):
        validate_edit_path(name, tmp_path)


def test_apply_edits_writes_valid_file(tmp_path: Path) -> None:
    changed = apply_edits([{"path": "src/new.py", "content": "print('ok')\n"}], tmp_path)
    assert changed == ["src/new.py"]
    assert (tmp_path / "src/new.py").read_text(encoding="utf-8") == "print('ok')\n"


def test_collect_project_files_skips_secrets_and_workflows(tmp_path: Path) -> None:
    (tmp_path / "agent.py").write_text("print('safe')", encoding="utf-8")
    (tmp_path / ".env").write_text("not for the prompt", encoding="utf-8")
    workflow = tmp_path / ".github" / "workflows" / "agent.yml"
    workflow.parent.mkdir(parents=True)
    workflow.write_text("name: workflow", encoding="utf-8")

    assert collect_project_files(tmp_path) == [{"path": "agent.py", "content": "print('safe')"}]
