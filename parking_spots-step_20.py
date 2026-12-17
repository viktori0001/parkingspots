# === Stage 20: Текстовая гистограмма ===
# Project: ParkingSpots
def build_owner_histogram(records, bar_width=30):
    counts = {}
    for record in records:
        owner = record.get('owner', 'unknown')
        counts[owner] = counts.get(owner, 0) + 1

    total = sum(counts.values())
    if total == 0:
        return 'Нет данных для отображения'

    lines = ['Распределение по владельцам']
    lines.append('=' * (max(len(name) for name in counts) + bar_width + 3))
    for owner in sorted(counts, key=lambda o: (-counts[o], o)):
        count = counts[owner]
        label = owner if len(owner) <= 18 else owner[:15] + '...'
        filled = int(round(count / total * bar_width))
        block = '#' * filled + '-' * (bar_width - filled)
        lines.append(f'{label:<18} {block:<{bar_width}} {count:>3}/{total}')
    lines.append('=' * (max(len(name) for name in counts) + bar_width + 3))
    lines.append(f'Всего записей: {total}')
    return '\n'.join(lines)


def print_owner_histogram(records, bar_width=30):
    print(build_owner_histogram(records, bar_width))


if __name__ == '__main__':
    sample = [
        {'owner': 'Иванов', 'status': 'occupied'},
        {'owner': 'Иванов', 'status': 'occupied'},
        {'owner': 'Петров', 'status': 'occupied'},
        {'owner': 'Иванов', 'status': 'free'},
        {'owner': 'Сидоров', 'status': 'occupied'},
        {'owner': 'Петров', 'status': 'free'},
    ]
    print_owner_histogram(sample)
