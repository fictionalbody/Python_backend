## Create Django App
- `uv init proj_name | uv init (--package) --no-workspace .`: Init uv project 
- `cd proj_name`: Move to proj folder
- `uv add django`: Install Django
- `uv add --group dev django-debug-toolbar`: Install Django debugger for dev
- `uv add --group prod gunicorn`: Install server for prod
- `uv sync or uv sync --no-dev --locked`: Sync dependencies for dev or prod 
- `uv run django-admin startproject proj_name .`: Django setup
- `uv run manage.py runserver`: Run dev server

### Aliases
- `alias uvm="uv run python manage.py"` - Create alias
- `uvm runserver` - Run alias

### Django CLI
- Create migration files for all apps: `python manage.py makemigrations`
- Or for a specific app: `python manage.py makemigrations users`
- Apply all migrations: `python manage.py migrate`
- Create super user: `python manage.py createsuperuser`
