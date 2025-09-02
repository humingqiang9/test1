import requests
import random
import string
import os

def generar_nombre_aleatorio(extension=".jpg"):
    """Genera un nombre de archivo aleatorio con una extensión dada."""
    letras = string.ascii_lowercase + string.digits
    nombre = ''.join(random.choice(letras) for _ in range(10))
    return nombre + extension

def descargar_imagen(url):
    """Descarga una imagen desde una URL y la guarda con un nombre aleatorio."""
    try:
        # Enviar solicitud GET a la URL
        respuesta = requests.get(url)
        respuesta.raise_for_status()  # Lanza una excepción para códigos de error HTTP
        
        # Determinar la extensión del archivo
        content_type = respuesta.headers.get('content-type')
        extensiones = {
            'image/jpeg': '.jpg',
            'image/png': '.png',
            'image/gif': '.gif',
            'image/webp': '.webp'
        }
        extension = extensiones.get(content_type, '.jpg') # Por defecto .jpg
        
        # Generar nombre de archivo aleatorio
        nombre_archivo = generar_nombre_aleatorio(extension)
        
        # Guardar la imagen
        with open(nombre_archivo, 'wb') as archivo:
            archivo.write(respuesta.content)
            
        print(f"Imagen descargada y guardada como: {nombre_archivo}")
        return nombre_archivo
        
    except requests.exceptions.RequestException as e:
        print(f"Error al descargar la imagen: {e}")
        return None

# Ejemplo de uso
if __name__ == "__main__":
    url_imagen = "https://www.python.org/static/img/python-logo.png"
    descargar_imagen(url_imagen)