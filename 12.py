import keyword

def is_valid_python_name(name):
    if not name:
        return False

    first_char = name[0]
    if not (first_char.isalpha() or first_char == '_'):
        return False

    for char in name[1:]:
        if not (char.isalnum() or char == '_'):
            return False

    if keyword.iskeyword(name):
        return False
    return True

user_input = input("Введите строку для проверки: ")
if is_valid_python_name(user_input):
    print("Это корректное имя в Python")
else:
    print("Это некорректное имя в Python")