# Point of Sale (POS)

A modern Point of Sale (POS) system built with **FastAPI**, **PostgreSQL**, and **Vanilla JavaScript**. The project provides a secure REST API with Role-Based Access Control (RBAC) and a lightweight admin dashboard for managing products, inventory, purchases, users, and suppliers.

---

## Features

- JWT Authentication
- Role-Based Access Control (RBAC)
- Product & Inventory Management
- Purchase Management
- Customer & Supplier Management
- User & Role Management
- File Upload Support
- Email Notifications
- RESTful API
- Soft Delete Support

---

## Tech Stack

### Backend

- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- JWT Authentication

### Frontend

- HTML
- CSS
- JavaScript (ES Modules)
- Bootstrap
- SB Admin 2

---

## Project Structure

```text
point_of_sale/
│
├── app/
│   ├── main.py
│   └── src/
│       ├── controllers/
│       ├── models/
│       ├── routers/
│       ├── schemas/
│       ├── services/
│       ├── validators/
│       └── access_control/
│
├── frontEnd/
├── images/
└── requirements.txt
```

---

## Getting Started

### Clone

```bash
git clone https://github.com/your-username/point_of_sale.git
cd point_of_sale
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate

Linux/macOS

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment

Create a `.env` file.

```env
POSTGRESQL_DATABASE_URL=
SECRET_KEY=
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Run Backend

```bash
uvicorn app.main:app --reload
```

Backend

```
http://127.0.0.1:8000
```

Swagger

```
http://127.0.0.1:8000/docs
```

### Run Frontend

Serve the `frontEnd` folder using any static server.

---

## Architecture

```
Client
    │
    ▼
FastAPI Router
    │
Controller
    │
Service
    │
SQLAlchemy ORM
    │
PostgreSQL
```

---

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## Roadmap

- Sales Module
- Reports & Dashboard
- Docker Support
- Unit Testing
- CI/CD Pipeline

---

## License

This project is intended for educational and portfolio purposes.

---

## Author

**Ishti Ahmed Tiham**

GitHub:
https://github.com/IshtiAhmedTiham