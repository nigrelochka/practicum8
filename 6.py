sentence = input("Введите предложение: ")

# Разбиваем на слова, переворачиваем и соединяем обратно
reversed_sentence = ' '.join(sentence.split()[::-1])

print("Предложение в обратном порядке:", reversed_sentence)