import random
import string


def count_words(text):
    """
    Cuenta el número de palabras en una cadena de texto.

    Args:
        text (str): La cadena de texto a analizar.

    Returns:
        int: El número de palabras en la cadena.
    """
    # Elimina espacios en blanco innecesarios al principio y al final
    text = text.strip()

    # Si la cadena está vacía, retorna 0
    if not text:
        return 0

    # Divide la cadena en palabras usando espacios como separadores
    # y cuenta la cantidad de elementos resultantes.
    words = text.split()
    return len(words)


def generate_random_filename():
    """Genera un nombre de archivo aleatorio con extensión .py."""
    filename_length = 10
    random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=filename_length))
    return f"{random_string}.py"


if __name__ == "__main__":
    # Ejemplo de uso
    sample_text = "Este es un ejemplo de una cadena con varias palabras."
    word_count = count_words(sample_text)
    print(f"El texto '{sample_text}' tiene {word_count} palabras.")

    # Generar y mostrar un nombre de archivo aleatorio
    filename = generate_random_filename()
    print(f"Nombre de archivo generado: {filename}")