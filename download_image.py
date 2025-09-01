import requests
import uuid
import os

def download_image(url, save_directory="./"):
    """
    Descarga una imagen desde una URL y la guarda con un nombre aleatorio.

    Args:
        url (str): La URL de la imagen a descargar.
        save_directory (str): El directorio donde se guardará la imagen. 
                              Por defecto es el directorio actual.
    """
    try:
        # Enviar solicitud GET a la URL
        response = requests.get(url)
        response.raise_for_status()  # Lanza una excepción para códigos de estado HTTP de error

        # Determinar la extensión del archivo desde el Content-Type
        content_type = response.headers.get('content-type')
        if content_type:
            if 'jpeg' in content_type or 'jpg' in content_type:
                extension = '.jpg'
            elif 'png' in content_type:
                extension = '.png'
            elif 'gif' in content_type:
                extension = '.gif'
            elif 'webp' in content_type:
                extension = '.webp'
            else:
                # Extensión por defecto si no se reconoce el tipo
                extension = '.jpg'
        else:
            extension = '.jpg'

        # Generar un nombre de archivo aleatorio
        random_filename = str(uuid.uuid4()) + extension
        file_path = os.path.join(save_directory, random_filename)

        # Guardar la imagen
        with open(file_path, 'wb') as f:
            f.write(response.content)

        print(f"Imagen descargada y guardada como: {file_path}")
        return file_path

    except requests.exceptions.RequestException as e:
        print(f"Error al descargar la imagen: {e}")
        return None

# Ejemplo de uso
if __name__ == "__main__":
    # URL de ejemplo (puedes cambiarla por la que desees)
    image_url = "https://upload.wikimedia.org/wikipedia/commons/thumb/6/66/Python-logo-notext.svg/1200px-Python-logo-notext.svg.png"
    
    # Directorio donde guardar la imagen (por defecto es el actual)
    save_dir = "./"
    
    # Descargar la imagen
    download_image(image_url, save_dir)