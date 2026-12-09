# === Stage 17: Общая сводка ===
# Project: ParkingSpots
from collections import Counter
from datetime import datetime


class ParkingSummary:
    def __init__(self, spots):
        self.spots = spots

    def count(self):
        return len(self.spots)

    def by_type(self):
        return Counter(spot.type for spot in self.spots)

    def available(self):
        return sum(1 for spot in self.spots if spot.status == "free")

    def occupied(self):
        return sum(1 for spot in self.spots if spot.status != "free")

    def latest(self, limit=5):
        return sorted(
            self.spots,
            key=lambda spot: spot.updated_at or datetime.min,
            reverse=True,
        )[:limit]

    def report(self):
        types = self.by_type()
        lines = [
            f"Всего мест: {self.count()}",
            f"Свободно: {self.available()}",
            f"Занято: {self.occupied()}",
            "",
            "Распределение по типам:",
        ]
        for spot_type, amount in types.most_common():
            lines.append(f"  {spot_type}: {amount}")
        lines.append("")
        lines.append("Самые свежие записи:")
        for spot in self.latest():
            lines.append(f"  {spot.number} [{spot.type}] {spot.status}")
        return "\n".join(lines)


class Spot:
    def __init__(self, number, spot_type, owner, status="free", updated_at=None):
        self.number = number
        self.type = spot_type
        self.owner = owner
        self.status = status
        self.updated_at = updated_at


def build_summary(spots):
    return ParkingSummary(list(spots))
