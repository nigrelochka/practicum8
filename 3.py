def count_unique_letters(text):
    unique_letters = set()
    for i in range(len(user_text)):
        unique_letters.add(user_text[i])
    return len(unique_letters)


user_text = input("Введите текст: ")
result = count_unique_letters(user_text)
print(f"Количество различных букв: {result}")