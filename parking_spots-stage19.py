# === Stage 19: Топ записей ===
# Project: ParkingSpots
def top_n_spots(spots, key, n):
    def sort_key(spot):
        value = spot.get(key, 0)
        return (value, spot.get("owner", ""), spot.get("number", ""))
    return sorted(spots, key=sort_key, reverse=True)[:n]

def top_n_spots_simple(spots, key, n):
    return sorted(spots, key=lambda s: s.get(key, 0), reverse=True)[:n]

def top_n_spots_with_tiebreak(spots, key, n, tie_key="owner"):
    return sorted(spots, key=lambda s: (s.get(key, 0), s.get(tie_key, "")), reverse=True)[:n]

if __name__ == "__main__":
    data = [
        {"number": "A1", "type": "normal", "owner": "Иван", "status": "free"},
        {"number": "B2", "type": "normal", "owner": "Мария", "status": "booked"},
        {"number": "C3", "type": "premium", "owner": "Олег", "status": "free"},
        {"number": "D4", "type": "normal", "owner": "Анна", "status": "free"},
        {"number": "E5", "type": "premium", "owner": "Сергей", "status": "booked"},
    ]
    top = top_n_spots(data, "type", 2)
    for spot in top:
        print(spot["number"], spot["type"], spot["owner"], spot["status"])
