Setup and troubleshooting for the project environment

If VS Code shows "could not be resolved" for imports (for example `flask_sqlalchemy`):

- Preferred: install dependencies into a venv and select that interpreter in VS Code.

  1. Create a virtual environment and install requirements:

     ```bash
     cd "c:\Users\Navaneeth\Downloads\NH_Skill_Match_project\SkillMatch Resume"
     python -m venv .venv
     # activate (CMD)
     .venv\Scripts\activate
     python -m pip install -r requirements.txt
     ```

  2. In VS Code: Ctrl+Shift+P → `Python: Select Interpreter` → choose the `.venv` interpreter.

- If your terminal in VS Code is not working or you only want to silence editor errors temporarily:

  - The workspace contains a `.vscode/settings.json` that disables missing-import diagnostics.
  - This does not install packages; it's only to prevent editor warnings while you fix the environment.

- To verify imports programmatically (run `check_env.py`):

  - Open an external terminal (CMD or PowerShell) and run:
    ```bash
    cd "c:\Users\Navaneeth\Downloads\NH_Skill_Match_project\SkillMatch Resume"
    python check_env.py
    ```

  - If `check_env.py` reports missing imports, install them with:
    ```bash
    python -m pip install Flask-SQLAlchemy Flask-Login Flask-WTF WTForms Werkzeug
    ```

If you want, I can also: create a simple script to create the venv and install deps, or commit these workspace settings to git. Tell me which you prefer.

Quick start (one-command)

- CMD (creates venv if missing, installs deps, runs project):

  ```cmd
  cd "c:\Users\Navaneeth\Downloads\NH_Skill_Match_project\SkillMatch Resume\scripts"
  start_project_cmd.bat
  ```

- PowerShell (same behavior):

  ```powershell
  cd "c:\Users\Navaneeth\Downloads\NH_Skill_Match_project\SkillMatch Resume\scripts"
  .\start_project_ps1.ps1
  ```

These scripts call `run_project.py`, which verifies imports (prints clear errors if missing) and then launches the Flask app.
