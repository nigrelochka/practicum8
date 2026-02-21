count = 0

while True:
    ticket = input("Введите номер билета: ").strip()
    count += 1

    # Проверяем, подходит ли билет для проверки на счастливость
    if len(ticket) % 2 == 0 and ticket.isdigit():
        half = len(ticket) // 2
        sum_first = sum(int(d) for d in ticket[:half])
        sum_second = sum(int(d) for d in ticket[half:])

        if sum_first == sum_second:
            print(f"Счастливый билет найден! Его порядковый номер: {count}")
            break