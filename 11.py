cities = input("Введите города через пробел: ").split()
winner='никто'
for i in range(1, len(cities)):
        prev_city = cities[i-1]
        current_city = cities[i]
        if current_city[0].lower() != prev_city[-1].lower():
            if i % 2 == 1:
                winner = "Петя"
            else:
                winner = "Вася"
        else:
            if len(cities) % 2 == 1:
                winner = "Петя"
            else:
                winner = "Вася"
print(f"Победитель: {winner}")