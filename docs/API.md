# Data Model & Internal API Reference

This is a CLI application, so there is no HTTP API. This document describes the **data
model** and the **internal Python API** (the service and repository layers) that you would
use when extending the app or writing tests.

## Data Model

### `users`
| Column          | Type (SQLite / MySQL)        | Notes                                  |
|-----------------|------------------------------|----------------------------------------|
| `id`            | INTEGER / INT (PK, auto)     | Primary key                            |
| `username`      | TEXT / VARCHAR(100), UNIQUE  | Login id                               |
| `password_hash` | TEXT / VARCHAR(255)          | `pbkdf2_sha256$iterations$salt$hash`   |
| `full_name`     | TEXT / VARCHAR(150)          | Display name                           |
| `created_at`    | TEXT / DATETIME              | Defaults to now                        |

### `members` *(originally `custmer`)*
| Column        | Type                          | Notes                |
|---------------|-------------------------------|----------------------|
| `id`          | INTEGER / INT (PK, auto)      | Primary key          |
| `name`        | TEXT / VARCHAR(150)           | Member name          |
| `address`     | TEXT / VARCHAR(1000)          | Address              |
| `joined_date` | TEXT / VARCHAR(50)            | Join date (string)   |
| `amount_paid` | REAL / DECIMAL(10,2)          | Dues paid            |

### `equipment` *(originally `jim_items`)*
| Column              | Type                       | Notes                       |
|---------------------|----------------------------|-----------------------------|
| `id`                | INTEGER / INT (PK, auto)   | Primary key                 |
| `name`              | TEXT / VARCHAR(150)        | Equipment name              |
| `purchase_date`     | TEXT / VARCHAR(50)         | Purchase date               |
| `last_service_date` | TEXT / VARCHAR(50), NULL   | Last service (optional)     |
| `active_users`      | INTEGER / INT              | Concurrent users            |

## Internal API

### `config.Settings`
```python
Settings.from_env() -> Settings          # build from environment / .env
settings.is_sqlite / settings.is_mysql   # backend flags
```

### `database.Database`
```python
db = Database(settings).connect()
db.init_schema()                         # idempotent table creation
db.query(sql, params=()) -> list[dict]   # SELECT → rows as dicts
db.execute(sql, params=()) -> int        # INSERT/UPDATE/DELETE → new id / rowcount
# Use `?` placeholders; they are translated to `%s` for MySQL automatically.
```

### `security`
```python
hash_password(password: str) -> str                 # salted PBKDF2 string
verify_password(password: str, stored: str) -> bool # constant-time check
```

### `services.AuthService`
```python
AuthService(user_repo)
.register(username, password, full_name) -> User    # validates + hashes; raises on dupes
.login(username, password) -> User                  # raises AuthenticationError on failure
```

### `services.MemberService`
```python
MemberService(member_repo)
.list_members() -> list[Member]
.add_member(name, address, joined_date, amount_paid) -> Member
```

### `services.EquipmentService`
```python
EquipmentService(equipment_repo)
.list_equipment() -> list[Equipment]
.add_equipment(name, purchase_date, last_service_date, active_users) -> Equipment
```

### Exceptions
All raised errors derive from `FitnessCentreError`:

```
FitnessCentreError
├── ConfigError
├── DatabaseError
│   └── DuplicateRecordError
├── AuthenticationError
└── ValidationError
```

## Example: extending the app

```python
from fitness_centre.config import Settings
from fitness_centre.database import Database
from fitness_centre.repositories import MemberRepository
from fitness_centre.services import MemberService

settings = Settings(backend="sqlite", sqlite_path=":memory:")
with Database(settings) as db:
    db.init_schema()
    members = MemberService(MemberRepository(db))
    members.add_member("Asha", "12 MG Road", "2026-01-10", "1500")
    print(members.list_members())
```
