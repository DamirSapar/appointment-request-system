import re
import uuid
import logging
from datetime import datetime, date

# F-05 Fix: Configure logging for security and failure audit
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

# Mock database of pre-existing bookings (Date -> List of booked time slots)
EXISTING_BOOKINGS = {
    "2026-12-04": ["10:00", "14:00"]
}

VALID_SERVICES = {"Consultation", "Technical Support", "Audit"}
VALID_TIMES = {"10:00", "12:00", "14:00", "16:00"}
EMAIL_REGEX = r"^[\w\.-]+@[\w\.-]+\.\w+$"

# -------------------------------------------------------------------
# 1. Input Validation Layer (Refactored with F-01 & F-05 Fixes)
# -------------------------------------------------------------------
def validate_appointment_input(name: str, email: str, service: str, app_date_str: str, app_time: str) -> list[str]:
    """Validates raw input data against domain rules with string sanitization and auditing."""
    errors = []
    
    # F-01 Fix: Apply explicit string stripping to prevent whitespace bypass
    clean_name = (name or "").strip()
    clean_email = (email or "").strip()
    
    if len(clean_name) < 2:
        errors.append("Client name must be at least 2 characters long.")
        
    if not clean_email or not re.match(EMAIL_REGEX, clean_email):
        errors.append("Invalid email format.")
        
    if service not in VALID_SERVICES:
        errors.append(f"Invalid service type. Allowed: {', '.join(sorted(VALID_SERVICES))}")
        
    try:
        app_date = datetime.strptime(app_date_str, "%Y-%m-%d").date()
        today = date.today()
        if app_date <= today:
            errors.append("Appointment date must be strictly in the future.")
        if app_date.weekday() in (5, 6):  # 5 = Saturday, 6 = Sunday
            errors.append("Appointments can only be scheduled on weekdays (Mon-Fri).")
    except ValueError:
        errors.append("Invalid date format. Use YYYY-MM-DD.")
        
    if app_time not in VALID_TIMES:
        errors.append(f"Invalid time slot. Allowed: {', '.join(sorted(VALID_TIMES))}")
        
    # F-05 Fix: Log validation failures for auditing
    if errors:
        logging.warning(f"Validation failed for attempt (email='{clean_email}'): {errors}")
        
    return errors

# -------------------------------------------------------------------
# 2. Core Business Logic Layer
# -------------------------------------------------------------------
def create_appointment(name: str, email: str, service: str, app_date_str: str, app_time: str) -> dict:
    """Processes booking logic after input validation."""
    # Step A: Run Input Validation
    validation_errors = validate_appointment_input(name, email, service, app_date_str, app_time)
    if validation_errors:
        return {"status": "ERROR", "errors": validation_errors}
    
    # Step B: Check Slot Availability
    booked_slots = EXISTING_BOOKINGS.get(app_date_str, [])
    if app_time in booked_slots:
        logging.warning(f"Slot conflict: Date {app_date_str} Time {app_time} is already booked.")
        return {"status": "ERROR", "errors": ["The requested time slot is already booked."]}
    
    # Step C: Reserve Slot & Build Booking Record
    booking_id = f"APPT-{uuid.uuid4().hex[:6].upper()}"
    if app_date_str not in EXISTING_BOOKINGS:
        EXISTING_BOOKINGS[app_date_str] = []
    EXISTING_BOOKINGS[app_date_str].append(app_time)
    
    logging.info(f"Booking successfully created: {booking_id}")
    return {
        "status": "SUCCESS",
        "booking_id": booking_id,
        "details": {
            "name": name.strip(),
            "email": email.strip(),
            "service": service,
            "date": app_date_str,
            "time": app_time
        }
    }

# -------------------------------------------------------------------
# 3. User-Facing Execution / Demonstration Interface
# -------------------------------------------------------------------
if __name__ == "__main__":
    print("--- Test 1: Valid Booking Request ---")
    res1 = create_appointment("Damir", "damir@example.com", "Consultation", "2026-12-10", "10:00")
    print(res1)

    print("\n--- Test 2: Unavailable Slot Conflict ---")
    res2 = create_appointment("Alex", "alex@example.com", "Audit", "2026-12-04", "10:00")
    print(res2)

    print("\n--- Test 3: Invalid Input (Weekend & Bad Email) ---")
    res3 = create_appointment("A", "bad-email", "Audit", "2026-12-05", "11:00")
    print(res3)