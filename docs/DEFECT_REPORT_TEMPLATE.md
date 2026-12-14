# ShopSphere – Defect Report & Tracking

## Defect Report Template

| Field | Description |
| :--- | :--- |
| **Defect ID** | DEF-XXX |
| **Title** | Short summary of the defect |
| **Module** | Auth / Products / Cart / Orders / Payments / Admin |
| **Severity** | Critical / High / Medium / Low |
| **Priority** | P0 / P1 / P2 / P3 |
| **Environment** | Local / Docker / CI (OS, Python, Browser) |
| **Steps to Reproduce** | Numbered reproduction steps |
| **Expected Result** | Expected system behavior |
| **Actual Result** | Observed system behavior |
| **Status** | Open / Fixed / Verified / Closed |

---

## Actual Defects Discovered During Testing

### DEF-001: RequestValidationError handler returned HTTP 500 on negative product price
- **Module**: Products / Exception Handling (`backend/app/core/exceptions.py`)
- **Severity**: High
- **Priority**: P1
- **Environment**: Windows 11, Python 3.11.9, FastAPI 0.115.6
- **Steps to Reproduce**:
  1. Authenticate as Admin.
  2. Send `POST /api/products` with `{"name": "Bad Price", "price": -10, "stock_quantity": 5, "sku": "BAD-001"}`.
- **Expected Result**: HTTP `422 Unprocessable Entity` with structured validation error JSON.
- **Actual Result**: HTTP `500 Internal Server Error` because `exc.errors()` contained non-JSON-serializable `Decimal` / `ValueError` context objects.
- **Status**: **Fixed & Verified** (Wrapped `exc.errors()` with `fastapi.encoders.jsonable_encoder`).

### DEF-002: Seeded `.test` domain emails rejected by Pydantic `EmailStr`
- **Module**: Authentication / Database Seeding (`backend/app/seed.py`)
- **Severity**: High
- **Priority**: P0
- **Environment**: Windows 11, Python 3.11.9, `email-validator==2.2.0`
- **Steps to Reproduce**:
  1. Attempt `POST /api/auth/login` with `admin@shopsphere.test`.
- **Expected Result**: HTTP `200 OK` with JWT access token.
- **Actual Result**: HTTP `422 Unprocessable Entity` (`The part after the @-sign is a special-use or reserved name that cannot be used with email`).
- **Status**: **Fixed & Verified** (Updated seed and test accounts to `@shopsphere.com`).
