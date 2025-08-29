import requests
import os
import uuid
from urllib.parse import urlparse

def download_image(url, save_directory="./"):
    """
    Descarga una imagen desde una URL y la guarda con un nombre aleatorio.

    Args:
        url (str): La URL de la imagen a descargar.
        save_directory (str): El directorio donde se guardará la imagen. Por defecto es el directorio actual.

    Returns:
        str: La ruta del archivo guardado o None si hubo un error.
    """
    try:
        # Enviar solicitud GET a la URL
        response = requests.get(url)
        response.raise_for_status()  # Lanza una excepción para códigos de estado HTTP de error

        # Obtener la extensión del archivo desde la URL
        parsed_url = urlparse(url)
        file_extension = os.path.splitext(parsed_url.path)[-1]
        
        # Si no se puede obtener la extensión, usar .jpg por defecto
        if not file_extension:
            file_extension = ".jpg"

        # Generar un nombre de archivo aleatorio
        random_filename = str(uuid.uuid4()) + file_extension
        
        # Combinar el directorio de guardado con el nombre del archivo
        file_path = os.path.join(save_directory, random_filename)

        # Guardar la imagen en el disco
        with open(file_path, 'wb') as f:
            f.write(response.content)

        print(f"Imagen descargada y guardada como: {file_path}")
        return file_path

    except requests.exceptions.RequestException as e:
        print(f"Error al descargar la imagen: {e}")
        return None
    except Exception as e:
        print(f"Error inesperado: {e}")
        return None

if __name__ == "__main__":
    # Ejemplo de uso
    image_url = input("Por favor, introduce la URL de la imagen a descargar: ")
    
    # Directorio donde se guardarán las imágenes (puedes cambiarlo)
    save_dir = "./descargas"
    
    # Crear el directorio si no existe
    os.makedirs(save_dir, exist_ok=True)
    
    # Descargar la imagen
    downloaded_file = download_image(image_url, save_dir)
    
    if downloaded_file:
        print(f"¡Éxito! La imagen se ha guardado en: {downloaded_file}")
    else:
        print("Falló la descarga de la imagen.")