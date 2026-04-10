# Gestor de Tareas Pro (Flask + SQL Server)

Aplicacion Flask con arquitectura modular, CRUD de tareas, dashboard (KPIs + graficos) y exportacion CSV.

## Requisitos

- Python 3.11+
- SQL Server local
- ODBC Driver 17/18 for SQL Server

## Configuracion

Editar `.env`:

```env
FLASK_ENV=development
SECRET_KEY=dev-secret-key-change-me
DB_HOST=localhost
DB_NAME=gestor_tareas
DB_USER=andres
DB_PASSWORD=andres19
DB_DRIVER=ODBC Driver 17 for SQL Server
DB_TRUSTED_CONNECTION=false
```

Si usas autenticacion de Windows:

```env
DB_TRUSTED_CONNECTION=true
DB_USER=
DB_PASSWORD=
```

## Instalacion

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Inicializar base de datos y tablas

```powershell
python init_db.py
```

Este comando:
- Conecta a `master`
- Crea la base `DB_NAME` si no existe
- Crea tablas ORM (`tasks`)

## Ejecutar

```powershell
python -m flask run
```

- Tareas: `http://127.0.0.1:5000/`
- Dashboard: `http://127.0.0.1:5000/dashboard`
- Reporte CSV: `http://127.0.0.1:5000/reports/tasks.csv`

## Troubleshooting SQL Server

- Error 18456: credenciales invalidas o sin permisos.
- Error 4060: la base no existe o el usuario no tiene acceso.
- Si usas instancia local, prueba `DB_HOST=localhost\\SQLEXPRESS`.
- Verifica que el login tenga permiso para crear base o crea la base manualmente.
