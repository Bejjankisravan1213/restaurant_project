# Restaurant Order Lifecycle API

This Django project manages restaurant orders through a defined lifecycle: Pending → Preparing → Ready → Served.

## Setup
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## API Endpoints
- `POST /api/orders/` → create new order
- `PATCH /api/orders/{id}/` → update status (must follow flow)
- `GET /api/orders/` → list orders
