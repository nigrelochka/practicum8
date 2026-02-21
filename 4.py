def find_char_with_three_occurrences(text):
    processed = []  # список уже обработанных символов
    result = []  # список для пар

    for i in range(len(text)):
        char = text[i]
        if char not in processed:
            count = 0
            for j in range(len(text)):
                if text[j] == char:
                    count += 1
            result.append([char, count])
            processed.append(char)
    for i in range(len(result)):
        if result[i][1]==3:
            return result[i][0]

user_text = input("Введите текст: ")
result = find_char_with_three_occurrences(user_text)
print(f"Символ, который встречается ровно 3 раза: {result}")