hint = input()
word = input()
print("\n" * 25)
mask = "*" * len(word) # Слово, которое видит игрок
attempts = 10 #Попытки
while attempts > 0:
    print(hint)
    print(mask)
    action = input("Буква или слово (0 - буква, 1 - слово)?")
    if action == "0":
        letter = input()
        new_mask = ""
        for i in range(len(word)):
            if word[i] == letter:
                new_mask += letter
            else:
                new_mask += mask[i]
        if new_mask == mask:  # буквы не было
            attempts -= 1
        mask = new_mask
    elif action == "1":
        guess = input()
        if guess == word:
            print("Победа!")
            break
        else:
            attempts -= 1
    if mask == word:  # все буквы открыты
        print(hint)
        print(mask)
        print("Победа!")
        break
if attempts == 0:
    print("Проигрыш!")