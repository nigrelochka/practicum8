def is_brackets_balanced(text):
    balance = 0
    for char in text:
        if char == '(':
            balance += 1
        elif char == ')':
            balance -= 1
            if balance < 0:  # Закрывающая скобка без открывающей
                return False
    return balance == 0

text = input("Введите текст: ")
if is_brackets_balanced(text):
    print("Скобки расставлены правильно!")
else:
    print("Ошибка в расстановке скобок!")