import os
import random
import string

def create_random_file():
    # Genera un nombre de archivo aleatorio
    random_name = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    file_path = os.path.join('test_folder', f'{random_name}.py')

    # Crea el contenido del script
    script_content = '''
import random

def main():
    print("Hello, World!")
    print(f"Random number: {random.randint(1, 100)}")

if __name__ == "__main__":
    main()
'''

    # Escribe el contenido en el archivo
    with open(file_path, 'w') as f:
        f.write(script_content)

    print(f"Script guardado en: {file_path}")

if __name__ == "__main__":
    create_random_file()