import random
import string

# Чтение содержимого файла с VBA-функцией
with open('/workspace/vba_sum_function.bas', 'r') as f:
    vba_code = f.read()

# Генерация случайного имени файла
random_name = ''.join(random.choices(string.ascii_letters + string.digits, k=10)) + '.bas'

# Сохранение кода в новый файл с случайным именем
with open(f'/workspace/{random_name}', 'w') as f:
    f.write(vba_code)

print(f"Файл VBA-функции успешно сохранен как: {random_name}")