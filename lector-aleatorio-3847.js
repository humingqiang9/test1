const fs = require('fs');

// Nombre del archivo a leer
const nombreArchivo = 'ejemplo.txt';

// Leer el archivo de forma asíncrona
fs.readFile(nombreArchivo, 'utf8', (err, data) => {
  if (err) {
    console.error('Error al leer el archivo:', err);
    return;
  }
  // Mostrar el contenido del archivo
  console.log('Contenido del archivo:');
  console.log(data);
});