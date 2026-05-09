# Django + MySQL Project

## Project Structure

```
django_mysql_project/
├── requirements.txt
├── .env.example          ← copy to .env and fill in your DB credentials
└── myproject/
    ├── manage.py
    ├── myproject/
    │   ├── settings.py   ← MySQL config lives here
    │   ├── urls.py
    │   └── wsgi.py
    └── myapp/
        ├── models.py     ← Category & Product models
        ├── views.py
        ├── urls.py
        └── admin.py
```

## Setup Steps

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

> **Note:** `mysqlclient` requires MySQL dev headers.
> - Ubuntu/Debian: `sudo apt install libmysqlclient-dev`
> - macOS: `brew install mysql`
> - Windows: Use `pip install PyMySQL` and add to `myproject/__init__.py`:
>   ```python
>   import pymysql
>   pymysql.install_as_MySQLdb()
>   ```

### 2. Create your MySQL database
```sql
CREATE DATABASE your_database_name CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 3. Configure environment
```bash
cp .env.example .env
# Edit .env with your DB credentials
```

### 4. Run migrations
```bash
cd myproject
python manage.py makemigrations
python manage.py migrate
```

### 5. Create admin user
```bash
python manage.py createsuperuser
```

### 6. Run the server
```bash
python manage.py runserver
```

## URLs
| URL | Description |
|-----|-------------|
| `http://localhost:8000/` | Product list page |
| `http://localhost:8000/admin/` | Django admin panel |
| `http://localhost:8000/api/products/` | JSON API endpoint |
