# HBnB Application

## Overview

HBnB is a modular Flask-based REST API that follows a clean layered architecture:

- **Presentation Layer** – API endpoints (Flask-RESTx)
- **Business Logic Layer** – Domain models + Facade service
- **Persistence Layer** – Repository pattern (currently in-memory; later replaced by SQLAlchemy)

The project is structured so that each layer has a clear responsibility and can evolve independently.

## Directory & File Purpose
hbnb/

├── app/                          # Core application package

│   ├── init.py               # Application factory (create_app). Creates the Flask app

│   │                             # and configures the Flask-RESTx API instance.

│   │

│   ├── api/                      # Presentation layer – HTTP endpoints

│   │   ├── init.py           # Makes 'api' a Python package

│   │   └── v1/                   # API version 1

│   │       ├── init.py       # Makes 'v1' a Python package

│   │       ├── users.py          # User-related endpoints (placeholder)

│   │       ├── places.py         # Place-related endpoints (placeholder)

│   │       ├── reviews.py        # Review-related endpoints (placeholder)

│   │       └── amenities.py      # Amenity-related endpoints (placeholder)

│   │

│   ├── models/                   # Business Logic – domain entities

│   │   ├── init.py           # Makes 'models' a Python package

│   │   ├── user.py               # User model (placeholder)

│   │   ├── place.py              # Place model (placeholder)

│   │   ├── review.py             # Review model (placeholder)

│   │   └── amenity.py            # Amenity model (placeholder)

│   │

│   ├── services/                 # Business Logic – orchestration

│   │   ├── init.py           # Creates and exports the Facade singleton

│   │   └── facade.py             # HBnBFacade class – single entry point that

│   │                             # coordinates models and repositories

│   │

│   └── persistence/              # Persistence layer

│       ├── init.py           # Makes 'persistence' a Python package

│       └── repository.py         # Abstract Repository interface +

│                                 # InMemoryRepository implementation

│

├── run.py                        # Application entry point. Creates the app and

│                                 # starts the development server.

│

├── config.py                     # Configuration classes (Config, DevelopmentConfig).

│                                 # Holds environment-specific settings.

│

├── requirements.txt              # Python package dependencies

│

└── README.md                     # Project documentation (this file)


### Layer Responsibilities

| Layer              | Location              | Responsibility                                      |
|--------------------|-----------------------|-----------------------------------------------------|
| Presentation       | `app/api/`            | HTTP request/response handling, input validation    |
| Business Logic     | `app/models/` + `app/services/` | Domain rules, object creation, orchestration via Facade |
| Persistence        | `app/persistence/`    | Storage and retrieval of objects (in-memory for now) |

## Setup & Installation

### 1. Create a virtual environment (recommended)

```bash
python3 -m venv venv
source venv/bin/activate          # Linux / macOS
# venv\Scripts\activate           # Windows
```
