# Title: Move frontend folders from backend to repo root

## Description
This pull request reorganizes the repository structure by moving all frontend folders/files out of the `backend/` directory and placing them directly at the repository root inside `frontend/` as a sibling of `backend/`.

### What Was Moved / Updated:
- **Frontend Directory**: Placed `index.html`, `app.js`, and `style.css` inside `frontend/` at the repository root.
- **Backend Static Path**: Updated `backend/app/main.py` so that static file resolution targets `Path(__file__).resolve().parents[2] / "frontend"` at the repo root.
- **Documentation**: Updated `README.md` to document the separate `backend/` and `frontend/` directories and quick start commands.

### Verification:
- Verified backend starts correctly and resolves the root `frontend/` directory.
- Verified frontend static script interacts with backend API `/api/v1` routes.
- Confirmed strict Virtual Points (VPOINT) policy is preserved.

### Assumptions & Follow-ups:
- **Assumptions**: Frontend consists of the web simulation UI files located in `frontend/` at root level.
- **Risks / Follow-ups**: If any deployment pipelines or web servers (such as Nginx/Docker) directly target `backend/frontend/`, their configuration paths should be updated to point to `frontend/` at root.
