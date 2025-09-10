
# Kannammal Agro — Role-Based Price App (Django + Tailwind + MySQL)

## Quick Start

```bash
python3 -m venv env && source env/bin/activate
pip install -r requirements.txt

export DJANGO_SECRET_KEY='dev-key'
export MYSQL_DATABASE='kannammal_agro'
export MYSQL_USER='root'
export MYSQL_PASSWORD='YOURPASS'
export MYSQL_HOST='127.0.0.1'
export MYSQL_PORT='3306'

python manage.py migrate
python manage.py seed_agro
python manage.py runserver 0.0.0.0:8000
```

Logins (password for all = `password`):
- farmer1 / farmer2 (role: FARMER)
- buyerhead (role: BUYER_HEAD)
- buyer (role: BUYER)
- manager (role: MANAGER)
- admin (role: ADMIN, also superuser)

## Role Workflows
- Farmer: `/farmers/submit/` and `/farmers/my/`
- Buyer Head: `/buyers/head/dashboard/` (Approve button; lowest price highlighted green per (Subcategory, Region))
- Buyer: `/buyers/dashboard/` (shows only active approvals)
- Manager: `/managers/reports/` (read-only reports; export CSV at `/buyers/export/approved.csv`)
- Admin: Django Admin `/admin/` for full CRUD, override approvals (toggle is_active).

Tailwind is via CDN in `templates/base.html` for simplicity.
