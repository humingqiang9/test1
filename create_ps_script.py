import os
import random
import string

# Генерируем случайное имя файла
random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
filename = f"get_processes_{random_suffix}.ps1"

# Содержимое скрипта PowerShell
ps_script_content = "Get-Process"

# Записываем содержимое в файл
with open(filename, 'w') as f:
    f.write(ps_script_content)

print(f"Скрипт PowerShell сохранен в файл: {filename}")