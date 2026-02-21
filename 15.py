secret = input()

print("\n" * 25)

attempts = 10

while attempts > 0:
    guess = input()

    bulls = 0
    cows = 0

    for i in range(4):
        if guess[i] == secret[i]:
            bulls += 1
        elif guess[i] in secret:
            cows += 1

    # Проверка победы
    if bulls == 4:
        print("Победа!")
        break

    print(f"Быков: {bulls} Коров: {cows}")

    attempts -= 1

if attempts == 0:
    print("Проигрыш!")