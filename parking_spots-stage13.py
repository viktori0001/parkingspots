# === Stage 13: Поиск дубликатов ===
# Project: ParkingSpots
def normalize_value(value):
    if value is None:
        return ''
    text = str(value).strip()
    text = text.lower()
    text = re.sub(r'[\s._-]+', ' ', text)
    return re.sub(r'\s+', ' ', text).strip()


def find_duplicates(spots):
    groups = {}
    for spot in spots:
        key = (
            normalize_value(getattr(spot, 'number', None)),
            normalize_value(getattr(spot, 'type', None)),
            normalize_value(getattr(spot, 'owner', None)),
        )
        groups.setdefault(key, []).append(spot)
    duplicates = [group for group in groups.values() if len(group) > 1]
    return duplicates


def get_duplicate_keys(spots):
    keys = set()
    for spot in spots:
        key = (
            normalize_value(getattr(spot, 'number', None)),
            normalize_value(getattr(spot, 'type', None)),
            normalize_value(getattr(spot, 'owner', None)),
        )
        keys.add(key)
    return keys
