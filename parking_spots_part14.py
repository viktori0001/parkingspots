# === Stage 14: Избранное ===
# Project: ParkingSpots
from dataclasses import dataclass, field
from typing import List, Set


@dataclass
class ParkingSpot:
    number: str
    type: str = "обычное"
    owner: str = "неизвестен"
    status: str = "свободно"
    is_favorite: bool = False

    def __post_init__(self):
        if self.is_favorite:
            self.mark_favorite()

    def mark_favorite(self) -> None:
        if not self.is_favorite:
            self.is_favorite = True
            self.status = "избранное"
            print(f"Место {self.number} добавлено в избранное")

    def unmark_favorite(self) -> None:
        if self.is_favorite:
            self.is_favorite = False
            self.status = "свободно"
            print(f"Место {self.number} удалено из избранного")

    def toggle_favorite(self) -> None:
        if self.is_favorite:
            self.unmark_favorite()
        else:
            self.mark_favorite()

    def is_in_favorite(self) -> bool:
        return self.is_favorite


class FavoriteManager:
    def __init__(self, spots: List[ParkingSpot]):
        self._spots = spots
        self._favorites: Set[ParkingSpot] = set()

    def add_favorite(self, spot: ParkingSpot) -> None:
        if spot in self._spots:
            spot.mark_favorite()
            self._favorites.add(spot)
        else:
            print(f"Место {spot.number} не найдено")

    def remove_favorite(self, spot: ParkingSpot) -> None:
        if spot in self._favorites:
            spot.unmark_favorite()
            self._favorites.discard(spot)
        else:
            print(f"Место {spot.number} не в избранном")

    def toggle_favorite(self, spot: ParkingSpot) -> None:
        if spot in self._favorites:
            self.remove_favorite(spot)
        else:
            self.add_favorite(spot)

    def get_favorite_spots(self) -> List[ParkingSpot]:
        return sorted(
            (s for s in self._favorites),
            key=lambda s: s.number,
        )

    def is_favorite(self, spot: ParkingSpot) -> bool:
        return spot in self._favorites

    def get_favorite_count(self) -> int:
        return len(self._favorites)

    def display_favorite_list(self) -> None:
        favorites = self.get_favorite_spots()
        if not favorites:
            print("Избранных мест нет")
            return
        print("Избранные места:")
        for spot in favorites:
            print(f"  {spot.number} ({spot.type}) - владелец: {spot.owner}")
