sentence = input("Введите предложение: ")

words = sentence.split()  # Разбиваем на слова

min_length = min(len(word) for word in words)
print(f"Длина самого короткого слова: {min_length}")