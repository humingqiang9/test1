const fs = require('fs');

// Nombre del archivo a leer (puedes cambiarlo según tus necesidades)
const nombreArchivo = 'ejemplo.txt';

// Leer el archivo de forma síncrona
try {
  const contenido = fs.readFileSync(nombreArchivo, 'utf8');
  console.log('Contenido del archivo:');
  console.log(contenido);
} catch (error) {
  console.error(`Error al leer el archivo ${nombreArchivo}:`, error.message);
}