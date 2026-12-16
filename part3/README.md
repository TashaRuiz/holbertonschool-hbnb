
# HBnB — Part 3: Authentication & Database Integration

## 📖 Overview

HBnB Part 3 focuses on evolving the HBnB RESTful API from an in-memory storage system into a persistent and secure backend.

This stage introduces user authentication, role-based access control, password encryption, and database integration using **Flask-JWT-Extended**, **Flask-Bcrypt**, and **SQLAlchemy**.

The application uses **SQLite** for development and is designed to support **MySQL** for production environments.

### ✨ Key Features

- **JWT Authentication:** Secure user authentication and token-based authorization.
- **Password Hashing:** Password protection using Flask-Bcrypt.
- **Database Integration:** Persistent data storage using SQLAlchemy ORM.
- **Role-Based Access Control:** Admin and regular user permissions.
- **User Management:** Create, retrieve, update, and manage users.
- **Place Management:** Manage places with ownership verification.
- **Review Management:** Create and manage reviews with validation and duplicate prevention.
- **Amenity Management:** Manage amenities with administrator-only write permissions.
- **Repository Pattern:** Separate database operations from business logic.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Backend programming language |
| Flask | RESTful API framework |
| Flask-JWT-Extended | JWT authentication |
| Flask-Bcrypt | Password hashing |
| SQLAlchemy | Object-relational mapping (ORM) |
| SQLite | Development database |
| MySQL | Production database compatibility |
| SQL | Database schema and CRUD operations |

---

## 📁 Project Structure

```text
part3/hbnb/
│
├── app/
│   ├── __init__.py
│   │
│   ├── api/
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── auth.py
│   │       ├── users.py
│   │       ├── places.py
│   │       ├── reviews.py
│   │       └── amenities.py
│   │
│   ├── models/
│   │   ├── base_model.py
│   │   ├── user.py
│   │   ├── place.py
│   │   ├── review.py
│   │   └── amenity.py
│   │
│   ├── persistence/
│   │   ├── repository.py
│   │   ├── user_repository.py
│   │   ├── place_repository.py
│   │   ├── review_repository.py
│   │   └── amenity_repository.py
│   │
│   └── services/
│       └── facade.py
│
├── config.py
├── run.py
├── schema.sql
├── seed.sql
├── test_crud.sql
└── README.md
```

### 📌 Main Components

**1. Application (`app/`)**

Contains the main application configuration, API endpoints, models, persistence layer, and business logic.

**2. API (`app/api/v1/`)**

Contains the RESTful API endpoints:

- `auth.py` — JWT login and authentication.
- `users.py` — User CRUD operations and administrator permissions.
- `places.py` — Place management, ownership checks, and amenity relationships.
- `reviews.py` — Review management, ownership validation, and duplicate prevention.
- `amenities.py` — Amenity management with administrator-restricted operations.

**3. Models (`app/models/`)**

Defines the database entities and their relationships:

- `base_model.py` — Base SQLAlchemy model with UUID primary keys and timestamps.
- `user.py` — User model with bcrypt password hashing.
- `place.py` — Place model and place-amenity association.
- `review.py` — Review model with rating validation.
- `amenity.py` — Amenity model.

**4. Persistence (`app/persistence/`)**

Handles database operations through the Repository Pattern.

- `repository.py` — Abstract Repository and SQLAlchemyRepository.
- `user_repository.py` — User-specific database queries, including email lookup.
- `place_repository.py` — Place persistence operations.
- `review_repository.py` — Review persistence operations.
- `amenity_repository.py` — Amenity persistence operations.

**5. Services (`app/services/`)**

- `facade.py` — Coordinates communication between API endpoints, business logic, models, and repositories.

**6. Configuration and SQL Files**

- `config.py` — Development and production configuration classes.
- `run.py` — Application entry point.
- `schema.sql` — SQL database table definitions (DDL).
- `seed.sql` — Initial administrator user and default amenities.
- `test_crud.sql` — SQL CRUD and database constraint verification.

---

## 🔐 Authentication & Authorization

HBnB Part 3 introduces JWT-based authentication to protect API resources.

The authentication system includes:

- User login and JWT access token generation.
- Token verification for protected endpoints.
- Password hashing with Flask-Bcrypt.
- Role-based authorization for administrator operations.
- Ownership verification for user-managed resources.

---

## 🗄️ Database Architecture

The application uses SQLAlchemy to interact with the database.

The database contains the following main entities:

- **User:** Stores user information and authentication data.
- **Place:** Represents properties created by users.
- **Review:** Stores reviews associated with users and places.
- **Amenity:** Represents amenities associated with places.

UUIDs are used as primary keys, while timestamps track record creation and updates.

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone <repository-url>
cd holbertonschool-hbnb/part3
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python3 run.py
```

> Make sure your environment variables and database configuration are properly configured before starting the application.

---

## 👥 Authors

**Nycole Medina**

Holberton School — HBnB Project, Part 3.

---

## 🎓 Project Context

This project is part of the Holberton School curriculum and demonstrates backend development concepts, including RESTful APIs, authentication, database integration, object-relational mapping, and software architecture.

**HBnB — Building a secure and persistent backend.**
