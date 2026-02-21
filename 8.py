sentence = input("Введите предложение: ")
words = sentence.split()  # Разбиваем на слова
sorted_words = sorted(words, key=len) #key=len — означает: сортировать по длине элемента (чем короче слово, тем раньше оно в списке)

print("Слова в порядке неубывания длин:")
print(' '.join(sorted_words))