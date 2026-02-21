def max_consecutive_spaces(text):
    max_count = 0
    current_count = 0

    i = 0
    while i < len(text):
        if text[i] == ' ' or text[i] == '\t' or text[i] == '\n':
            current_count += 1
            if current_count > max_count:
                max_count = current_count
        else:
            current_count = 0
        i += 1

    return max_count

user_text = input("Введите текст: ")
result = max_consecutive_spaces(user_text)
print(f"максимальное количество последовательных пробельных символов: {result}")