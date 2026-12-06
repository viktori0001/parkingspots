# === Stage 16: Просмотр истории ===
# Project: ParkingSpots
def format_spot_history(spot, events):
    lines = []
    lines.append(f"Место #{spot['number']} ({spot['type']})")
    lines.append(f"Владелец: {spot['owner']}")
    lines.append(f"Статус: {spot['status']}")
    lines.append("-" * 20)
    for event in events:
        lines.append(f"{event['date']} {event['time']:02d}:{event['time'][2:]} {event['action']}")
    return "\n".join(lines)


def show_spot_history(spot_id, events):
    spot = None
    for s in spots:
        if s['number'] == spot_id:
            spot = s
            break
    if spot is None:
        print(f"Место #{spot_id} не найдено")
        return
    print(format_spot_history(spot, events))


def load_spots():
    global spots
    spots = []
    with open('spots.json') as f:
        spots = json.load(f)


def save_spots():
    with open('spots.json', 'w') as f:
        json.dump(spots, f, indent=2)


load_spots()
spots = [
    {'number': 'A1', 'type': 'обычное', 'owner': 'Иванов А.', 'status': 'свободно'},
    {'number': 'B2', 'type': 'VIP', 'owner': 'Сидоров Б.', 'status': 'занято'}
]
events = [
    {'date': '2024-01-15', 'time': '10:30', 'action': 'Бронь создана'},
    {'date': '2024-01-15', 'time': '11:00', 'action': 'Оплата произведена'},
    {'date': '2024-01-15', 'time': '18:00', 'action': 'Выезд'}
]
show_spot_history('A1', events)
