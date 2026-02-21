def max_repeating_chars(text):
    max_count = 1
    current_count = 1

    for i in range(len(text)-1):
        if text[i] == text[i + 1]:
            current_count += 1
            if current_count > max_count:
                max_count = current_count
        else:
            current_count = 1  # сброс счётчика

    return max_count


user_text = input("Введите текст: ")
result = max_repeating_chars(user_text)
print(f"Максимальное число одинаковых символов подряд: {result}")