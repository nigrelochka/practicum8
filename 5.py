def unique_chars_in_one_string(s1, s2, s3):
    set1 = set(s1)
    set2 = set(s2)
    set3 = set(s3)

    # Символы, уникальные для каждой строки
    unique_to_s1 = set1 - set2 - set3
    unique_to_s2 = set2 - set1 - set3
    unique_to_s3 = set3 - set1 - set2

    # Объединяем все уникальные символы
    result = unique_to_s1 | unique_to_s2 | unique_to_s3

    return sorted(result)

str1 = input("Введите первую строку: ")
str2 = input("Введите вторую строку: ")
str3 = input("Введите третью строку: ")
unique_chars = unique_chars_in_one_string(str1, str2, str3)
print(f"Символы, встречающиеся только в одной строке: {', '.join(unique_chars)}")