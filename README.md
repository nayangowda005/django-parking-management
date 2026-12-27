# Smart Parking Management System (Django + DRF)

A full-stack **Smart Parking Management System** built with **Python**, **Django**, **Django REST Framework (DRF)**, and **Vanilla JavaScript**. This project demonstrates **loose coupling** and clean layered architecture by separating database persistence, pluggable pricing rules, core business logic, API serialization, and the frontend dashboard.

---

## Features

- **Multi-Floor Slot Management:** Tracks real-time availability (`Available` vs. `Occupied`) across multiple parking floors.
- **Vehicle Check-In & Check-Out:** Parks vehicles with entry timestamps and calculates parking duration and fare upon checkout.
- **Instant Fare Receipts:** Generates live checkout receipts with floor, slot, vehicle number, duration, and total fare.
- **Loosely Coupled Pricing Engine:** Uses the **Strategy Pattern** (`HourlyPricing`, `FlatPricing`) so fare rules can be swapped without modifying core business logic or views.
- **RESTful API + Interactive Dashboard:** Clean JSON endpoints (`GET /api/dashboard/`, `POST /api/park/`, `POST /api/checkout/`) consumed asynchronously by an HTML/CSS/JS frontend.
- **Django Admin Integration:** Built-in `/admin/` interface for inspecting and managing slot records.

---

## Project Architecture

```text
parking_project/
├── config/                  # Global Django settings & root URL routing
│   ├── settings.py
│   └── urls.py
├── parking/                 # Core application module
│   ├── models.py            # Database schema (ParkingSlot ORM model)
│   ├── pricing.py           # Pluggable pricing strategies (ABC, HourlyPricing, FlatPricing)
│   ├── services.py          # Framework-agnostic business logic (ParkingService)
│   ├── serializers.py       # DRF input validation & JSON serialization
│   ├── views.py             # Thin HTTP/API views & template rendering
│   ├── urls.py              # App-level API & frontend routes
│   ├── admin.py             # Django Admin model registration
│   └── templates/parking/
│       └── index.html       # Responsive frontend dashboard (HTML/CSS/JS)
├── manage.py
└── .gitignore
```

---

## API Endpoints

| Method | Endpoint          | Description                                                                                         |
| :----- | :---------------- | :-------------------------------------------------------------------------------------------------- |
| `GET`  | `/`               | Renders the interactive frontend parking dashboard                                                  |
| `GET`  | `/api/dashboard/` | Returns total, available, and occupied slot counts and floor grids                                  |
| `POST` | `/api/park/`      | Parks a vehicle (`floor_num`, `slot_num`, `vehicle_no`, `start_time`)                               |
| `POST` | `/api/checkout/`  | Checks out a vehicle (`floor_num`, `slot_num`, `vehicle_no`, `end_time`) and returns a fare receipt |

---

## Local Setup & Installation

### 1. Clone the Repository

```bash
git clone git@github.com:nayangowda005/django-parking-management.git
cd django-parking-management
```

### 2. Create & Activate a Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install django djangorestframework
```

### 4. Apply Database Migrations & Run the Server

```bash
python manage.py migrate
python manage.py runserver
```

Open **`http://127.0.0`** in your browser to use the dashboard.
