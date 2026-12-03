<div align="center">

# Point Of Sale

### A role-based Point-of-Sale platform for sales, inventory, purchasing, and staff management.

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.140-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15+-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)](https://www.sqlalchemy.org/)
[![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)

A full-stack Point-of-Sale system with a **FastAPI** backend, **PostgreSQL** database, and a lightweight **vanilla JavaScript** admin dashboard. Built around a clean layered architecture, granular **role-based access control (RBAC)**, automated purchasing workflows, and a responsive back-office UI.

</div>

---

## Table of Contents

- [Overview](#overview)
- [Key Highlights](#key-highlights)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Database Schema](#database-schema)
- [API Reference](#api-reference)
- [Getting Started](#getting-started)
- [Environment Variables](#environment-variables)
- [Running the Application](#running-the-application)
- [How It Works](#how-it-works)
- [Roadmap](#roadmap)
- [Author](#author)
- [License](#license)

---

## Overview

**CounterPoint POS** is a complete back-office and point-of-sale management system designed for small-to-medium retail operations. It centralizes product catalogs, suppliers, customers, purchasing, stock, staff accounts, and access control into a single API-driven platform.

The backend exposes a versioned REST API (`/api/v1`) secured with **JWT authentication** and **permission-based authorization**. Every protected endpoint declares the exact permission it requires (for example `category.create` or `purchase.read`), making the system easy to extend with new roles without touching authorization logic.

The frontend is a hash-routed single-page admin application built on the **SB Admin 2** theme. It consumes the API directly, stores the JWT in `localStorage`, and renders CRUD screens for each module.

---

## Key Highlights

- **Layered backend architecture** — routers → controllers → validators → services → models, with schemas and shared config kept separate.
- **Granular RBAC** — roles, permissions, and role-permission mappings enforced through a reusable FastAPI dependency.
- **Transactional purchasing** — a single purchase request creates an order, a billing record, and one stock item per purchased unit.
- **Consistent CRUD API** — every master-data module supports create, paginated read, update, and soft delete.
- **Advanced querying** — server-side pagination via `fastapi-pagination` plus filtering definitions per module.
- **File management** — uploaded images are stored with UUID-prefixed filenames and soft-deleted files are moved rather than destroyed.
- **Email notifications** — HTML email templates for create, update, and delete events on users, brands, and customers.
- **Soft deletes everywhere** — records are marked with `deleted_at` instead of being physically removed.
- **Auto-provisioned schema** — database tables are created automatically from SQLAlchemy models on startup.

---

## Features

### Authentication & Access Control
- Email/password login with Argon2 password hashing.
- Stateless JWT bearer tokens with configurable expiry.
- Role and permission management (`role`, `permission`, `rolepermissions`).
- Route-level authorization via `require_permission("module.action")`.
- Passwords and credentials are never returned in a meaningful form to the client.

### Product & Inventory Management
- **Categories** with unique code validation and image uploads.
- **Sub-categories** linked to parent categories.
- **Brands** with logo uploads.
- **Product templates** linking category, sub-category, and brand with MRP, tax, and stock metadata.
- Paginated listing with filtering and soft deletes.

### Purchasing & Stock
- **Purchase orders** tied to a supplier, product, and brand.
- Automatic **billing record** creation (total, discount, net total, payment method, paid, due).
- Automatic **stock generation** — one stock entry per purchased quantity.
- Purchase read/update/delete with cascade handling for billing and stock records.

### Customer & Supplier Management
- Customer profiles with contact details and status.
- Supplier records used by the purchasing workflow.
- Email notifications on create, update, and delete.

### Staff Management
- User accounts with roles, branches, phone, address, and profile image.
- Password hashing plus confirm-password validation.
- Account status and soft-delete support.
- Role assignment and permission inheritance.

### Platform Capabilities
- Versioned API routing (`/api/v1`).
- Consistent response schemas with Pydantic.
- Centralized database session dependency (`DbSession`).
- CORS configured for the local frontend dev server.
- Auto-generated interactive API docs.

---

## Tech Stack

| Layer | Technologies |
| --- | --- |
| **Backend framework** | FastAPI, Starlette, Uvicorn |
| **Database** | PostgreSQL, SQLAlchemy 2.0, psycopg2 |
| **Validation & schemas** | Pydantic v2, pydantic-settings, email-validator |
| **Authentication** | python-jose (JWT), OAuth2PasswordBearer, pwdlib, argon2-cffi |
| **Pagination** | fastapi-pagination |
| **Email** | SMTP (`secure-smtplib`), Jinja2 templates, premailer |
| **Frontend** | HTML5, CSS3, vanilla JavaScript (ES modules), SB Admin 2, Font Awesome, jQuery, Bootstrap |
| **Configuration** | python-dotenv, environment variables |
| **Tooling** | FastAPI CLI, watchfiles, rich, typer |

---

## Architecture

The backend follows a **layered, feature-oriented architecture**:

```
Request
   │
   ▼
Router (app/src/routers)           → registers versioned route groups
   │
   ▼
Controller (app/src/controllers)   → request handling, business flow
   │
   ├── Validator (app/src/validators)  → uniqueness / business rules
   ├── Authorization (access_control)  → JWT + permission checks
   ├── Service (app/src/services)      → email + side effects
   │
   ▼
Model (app/src/models)             → SQLAlchemy ORM entities
   │
   ▼
Database (PostgreSQL)
```

Cross-cutting concerns live in `config/` (database session and initialization), `schemas/` (Pydantic request/response models), and `utils/` (password hashing and file storage).

---

## Project Structure

```
point_of_sale/
├── app/
│   ├── main.py                       # FastAPI app, CORS, lifespan, router mounting
│   └── src/
│       ├── access_control/
│       │   ├── authentication/       # login, JWT, dependencies, roles, permissions
│       │   └── authorization/        # require_permission dependency
│       ├── config/
│       │   └── database.py           # engine, session, Base, init_db
│       ├── controllers/api/v1/       # module controllers (CRUD endpoints)
│       ├── filters/                  # query filter definitions
│       ├── models/                   # SQLAlchemy models
│       ├── routers/v1/               # API router registry (/api/v1)
│       ├── schemas/                  # Pydantic request/response schemas
│       ├── services/                 # email notification services
│       ├── template/                 # HTML email templates
│       ├── utils/                    # file storage + password hashing
│       └── validators/               # reusable validation dependencies
├── frontEnd/
│   ├── index.html                    # SPA shell
│   ├── assets/
│   │   ├── css/                      # theme + custom styles
│   │   └── js/
│   │       ├── app.js                # entry point
│   │       ├── router.js             # hash-based router
│   │       ├── routes.js             # route table
│   │       ├── components/           # sidebar + topbar
│   │       ├── pages/                # per-module page logic
│   │       └── utils/                # shared helpers
│   ├── components/                   # sidebar/topbar HTML fragments
│   ├── pages/                         # per-module HTML views
│   ├── scss/                          # SB Admin 2 source styles
│   └── vendor/                        # local frontend dependencies
├── images/
│   ├── upload/                        # active uploaded images
│   └── delete/                        # soft-deleted images
├── requirments.txt                    # pinned Python dependencies
└── README.md
```

---

## Database Schema

The data model is centered on catalog, purchasing, and access-control domains.

```mermaid
erDiagram
    USERS }o--|| ROLES : has
    ROLES ||--o{ ROLE_PERMISSIONS : grants
    PERMISSIONS ||--o{ ROLE_PERMISSIONS : assigned
    CATEGORIES ||--o{ SUB_CATEGORIES : contains
    CATEGORIES ||--o{ PRODUCT_TEMPLATE : classifies
    SUB_CATEGORIES ||--o{ PRODUCT_TEMPLATE : classifies
    BRANDS ||--o{ PRODUCT_TEMPLATE : brands
    SUPPLIERS ||--o{ PURCHASE_ORDER : supplies
    PRODUCT_TEMPLATE ||--o{ PURCHASE_ORDER : purchased_as
    PURCHASE_ORDER ||--|| PURCHASE_BILLING : billed_by
    PURCHASE_ORDER ||--o{ PURCHASE_STOCK : generates
```

**Core entities**

| Entity | Purpose |
| --- | --- |
| `UserModel` | Staff accounts, linked to a role |
| `RolesModel` / `PermissionModel` / `RolePermissions` | RBAC definitions and mappings |
| `CategoryModel` / `SubCategoryModel` / `BrandModel` | Catalog hierarchy |
| `ProductTemplateModel` | Product master record |
| `CustomerModel` / `SuplierModel` | Business contacts |
| `PurchaseOrderModel` | Purchase transaction header |
| `PurchaseBillingModel` | Payment and billing breakdown |
| `PurchaseStockModel` | Individual generated stock items |

---

## API Reference

**Base URL:** `http://127.0.0.1:8000/api/v1`

All routes except login require a valid `Authorization: Bearer <token>` header. Interactive documentation is available at `/docs` (Swagger UI) and `/redoc` (ReDoc).

| Module | Base Path | Methods | Permission Prefix |
| --- | --- | --- | --- |
| Authentication | `/login` | `POST` | — |
| Category | `/category` | `POST`, `GET`, `PUT /{id}`, `DELETE /{id}` | `category.*` |
| Sub-category | `/subcategory` | `POST`, `GET`, `PUT /{id}`, `DELETE /{id}` | `subcategory.*` |
| Brand | `/brand` | `POST`, `GET`, `PUT /{id}`, `DELETE /{id}` | `brand.*` |
| Product Template | `/product_template` | `POST`, `GET`, `PUT /{id}`, `DELETE /{id}` | `producttemplate.*` |
| Customer | `/customer` | `POST`, `GET`, `PUT /{id}`, `DELETE /{id}` | `customer.*` |
| Supplier | `/suplier` | `POST`, `GET`, `PUT /{id}`, `DELETE /{id}` | `suplier.*` |
| User | `/user` | `POST`, `GET`, `PUT /{id}`, `DELETE /{id}` | `user.*` |
| Purchase | `/purchase` | `POST`, `GET`, `PUT /{id}`, `DELETE /{id}` | `purchase.*` |
| Role | `/role` | `POST` | `role.create` |
| Permission | `/permission` | `POST` | `permission.create` |
| Role Permissions | `/rolepermissions` | `POST` | `role_permission.create` |

> **Note:** list endpoints return paginated responses (`Page[T]`) and support `page` / `size` query parameters. Filters are defined per module under `app/src/filters/`.

**Login example**

```bash
curl -X POST http://127.0.0.1:8000/api/v1/login/ \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@example.com", "password": "your-password"}'
```

```json
{
  "token": "<jwt-token>",
  "token_type": "bearer"
}
```

**Authenticated request example**

```bash
curl http://127.0.0.1:8000/api/v1/category/ \
  -H "Authorization: Bearer <jwt-token>"
```

---

## Getting Started

### Prerequisites

- Python **3.12+**
- PostgreSQL **13+**
- A static file server for the frontend (e.g. VS Code **Live Server**)

### 1. Clone the repository

```bash
git clone git@github.com:IshtiAhmedTiham/point_of_sale.git
cd point_of_sale
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate        # Linux / macOS
# venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash
pip install -r requirments.txt
```

> The dependency file is currently named `requirments.txt`. If you prefer the conventional spelling, rename it to `requirements.txt` and update the command accordingly.

### 4. Configure environment variables

Create a `.env` file in the project root. See [Environment Variables](#environment-variables) for the full list.

### 5. Create the database

```sql
CREATE DATABASE point_of_sale;
```

Database tables are created automatically on application startup through `init_db()`.

---

## Environment Variables

| Variable | Description |
| --- | --- |
| `POSTGRESQL_DATABASE_URL` | SQLAlchemy PostgreSQL connection string, e.g. `postgresql://user:password@localhost:5432/point_of_sale` |
| `SECRET_KEY` | Secret used to sign JWT tokens |
| `ALGORITHM` | JWT signing algorithm, e.g. `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Access token lifetime in minutes |
| `EMAIL_SENDER` | Sender email address used for notifications |
| `EMAIL_PASSWORD` | Sender email password or app password |
| `SMTP_SERVER` | SMTP host for outgoing email |
| `SMTP_PORT` | SMTP port (commonly `587` or `465`) |

> `.env` is git-ignored. Never commit real credentials or secrets. Use an app-specific email password where possible.

---

## Running the Application

### Backend

```bash
source venv/bin/activate
uvicorn app.main:app --reload
```

- API: `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

### Frontend

Serve the `frontEnd/` directory with a static server on **port 5500**, which matches the CORS configuration in `app/main.py`.

```bash
# Example using Python's built-in server
python3 -m http.server 5500 --directory frontEnd
```

Then open `http://127.0.0.1:5500` in your browser and sign in. The login page is also available at `frontEnd/pages/access_control/login.html`.

---

## How It Works

1. **Login** — credentials are verified against the hashed password stored in `users`; a signed JWT is returned.
2. **Authorization** — protected routes decode the token, load the current user with role permissions, and compare against the required permission code.
3. **CRUD flows** — controllers validate input, apply module filters, persist via SQLAlchemy, and return typed Pydantic responses.
4. **Purchasing** — a purchase creates a purchase order, an associated billing record, and one stock row per unit purchased inside a single transaction.
5. **Soft deletes** — delete endpoints set `deleted_at`; related uploaded files are moved from `images/upload` to `images/delete`.
6. **Notifications** — create, update, and delete operations trigger HTML email notifications through the corresponding service and template.

---

## Roadmap

- [ ] Automated test suite (unit + integration)
- [ ] Alembic database migrations
- [ ] Docker Compose for API + PostgreSQL
- [ ] Sales/checkout POS terminal flow
- [ ] Sales reporting and dashboards backed by real data
- [ ] Refresh tokens and token revocation
- [ ] CI/CD pipeline and deployment guide

---

## Author

**Ishti Ahmed Tiham**

- GitHub: [@IshtiAhmedTiham](https://github.com/IshtiAhmedTiham)
- Repository: [point_of_sale](https://github.com/IshtiAhmedTiham/point_of_sale)

---

## License

This project is currently provided for educational and portfolio purposes without an explicit license. Add a `LICENSE` file (for example, MIT) to define usage terms.

---

<div align="center">

Built with FastAPI, PostgreSQL, and a lot of attention to clean backend structure.

</div>
