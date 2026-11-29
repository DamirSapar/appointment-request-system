# Software Engineering — Assignment 06: Appointment Request System

This repository contains the code-based implementation for **Assignment #06 (Software Engineering)**. It features a lightweight **Appointment Request System** written in Python, featuring strict multi-layer separation (input validation, core domain logic, and demonstration UI/execution), auditing logs, and input sanitization.

---

## 📌 Features & Business Rules

1. **Input Validation (`validate_appointment_input`)**
   - **Client Name:** Minimum 2 characters (whitespace sanitized).
   - **Client Email:** Validated against standard regex pattern (`user@example.com`).
   - **Service Types:** Restricted to `Consultation`, `Technical Support`, and `Audit`.
   - **Appointment Date:** Must be strictly in the future (ISO format `YYYY-MM-DD`) and restricted to weekdays (Mon–Fri).
   - **Time Slots:** Fixed available slots (`10:00`, `12:00`, `14:00`, `16:00`).

2. **Core Logic & Slot Reservation (`create_appointment`)**
   - Verifies input parameters against business constraints.
   - Prevents double-booking by checking against an existing slot schedule state.
   - Returns a structured dictionary output with status (`SUCCESS` / `ERROR`) and generates a unique `booking_id` (`APPT-XXXXXX`).

3. **Auditing & Refactored Fixes**
   - **F-01 Fix:** Implicit and explicit string sanitization (`.strip()`) to prevent whitespace validation bypasses.
   - **F-05 Fix:** Audit logging configured via Python `logging` to track validation failures and scheduling conflicts.

---

## 🛠 Tech Stack & Requirements

- **Language:** Python 3.10+
- **Environment/Package Manager:** [`uv`](https://github.com/astral-sh/uv) (or standard Python virtual environment)
- **Dependencies:** Standard Python Library (`re`, `uuid`, `logging`, `datetime`)

---

## 🚀 How to Run

### Option 1: Using `uv` (Recommended)

1. Clone this repository:
   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. Initialize virtual environment and run script:
   ```bash
   uv venv
   source .venv/bin/activate
   uv run appointment_service.py
   ```

### Option 2: Standard Python

1. Execute directly with standard Python 3:
   ```bash
   python3 appointment_service.py
   ```

---

## 🧪 Sample Execution Output

```text
2026-11-29 17:00:00,000 [INFO] Booking successfully created: APPT-B4F1A9
--- Test 1: Valid Booking Request ---
{'status': 'SUCCESS', 'booking_id': 'APPT-B4F1A9', 'details': {'name': 'Damir', 'email': 'damir@example.com', 'service': 'Consultation', 'date': '2026-12-10', 'time': '10:00'}}

2026-11-29 17:00:00,001 [WARNING] Slot conflict: Date 2026-12-04 Time 10:00 is already booked.

--- Test 2: Unavailable Slot Conflict ---
{'status': 'ERROR', 'errors': ['The requested time slot is already booked.']}

2026-11-29 17:00:00,002 [WARNING] Validation failed for attempt (email='bad-email'): ['Client name must be at least 2 characters long.', 'Invalid email format.', 'Appointments can only be scheduled on weekdays (Mon-Fri).', 'Invalid time slot. Allowed: 10:00, 12:00, 14:00, 16:00']

--- Test 3: Invalid Input (Weekend & Bad Email) ---
{'status': 'ERROR', 'errors': ['Client name must be at least 2 characters long.', 'Invalid email format.', 'Appointments can only be scheduled on weekdays (Mon-Fri).', 'Invalid time slot. Allowed: 10:00, 12:00, 14:00, 16:00']}
```

---

## 📄 License & Student Details

- **Assignment:** #06 (Software Engineering)
- **Implementation:** Individual Task (Code-based Python module)