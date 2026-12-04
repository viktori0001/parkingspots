# === Stage 15: Статусы записей ===
# Project: ParkingSpots
STAGE = 15
TOTAL_STAGES = 66

LIFE_CYCLE_STATUSES = (
    "AVAILABLE",
    "BOOKED",
    "OCCUPIED",
    "MAINTENANCE",
    "REMOVED",
)

STATUS_TRANSITIONS = {
    "AVAILABLE": ("BOOKED", "MAINTENANCE", "REMOVED"),
    "BOOKED": ("OCCUPIED", "AVAILABLE", "REMOVED"),
    "OCCUPIED": ("AVAILABLE", "MAINTENANCE", "REMOVED"),
    "MAINTENANCE": ("AVAILABLE", "REMOVED"),
    "REMOVED": (),
}


def is_valid_transition(current_status, next_status):
    return next_status in STATUS_TRANSITIONS.get(current_status, ())


def status_history_log(current_status, next_status):
    return {
        "from": current_status,
        "to": next_status,
        "valid": is_valid_transition(current_status, next_status),
    }


def normalize_status(value):
    if value in LIFE_CYCLE_STATUSES:
        return value
    raise ValueError(
        f"Недопустимый статус: {value!r}. "
        f"Допустимые: {', '.join(LIFE_CYCLE_STATUSES)}"
    )
