# Ecommerce Order Inventory

Company-level Flask REST API portfolio project.

## Run locally

### Windows PowerShell
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run.py
```

### Windows CMD
```bat
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

Open: http://127.0.0.1:5000/
Health: http://127.0.0.1:5000/health
API base: http://127.0.0.1:5000/api/v1

## Tests
```bash
pytest -q
```

Database: SQLite by default for zero-setup local execution. SQLAlchemy models are included and Alembic can be added for production migrations.
