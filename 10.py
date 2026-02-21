sentence = input("Введите предложение: ")
words = sentence.split()

first_word = words[0]  # Запоминаем первое слово
result_words = []

for word in words[1:]:  # Проверяем все слова, кроме первого
    if word != first_word and len(word) == len(set(word)):
        result_words.append(word)

    print("Подходящие слова:", ", ".join(result_words))