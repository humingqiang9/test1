import random
import string


def generate_random_filename(length=8, extension=".py"):
    """Generates a random filename with a specified extension."""
    letters_and_digits = string.ascii_letters + string.digits
    random_string = ''.join(random.choice(letters_and_digits) for _ in range(length))
    return random_string + extension


def create_hello_world_script():
    """Creates a Python script with a hello world function."""
    filename = generate_random_filename()
    code = '''def hello_world():
    print('Привет, мир!')

if __name__ == '__main__':
    hello_world()
'''
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(code)
    
    print(f"Скрипт сохранен в файл: {filename}")


if __name__ == '__main__':
    create_hello_world_script()