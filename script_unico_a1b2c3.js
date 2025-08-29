const fs = require('fs');

const nombreArchivo = 'archivo.txt';

fs.readFile(nombreArchivo, 'utf8', (err, data) => {
  if (err) {
    console.error('No se pudo leer el archivo:', err);
    return;
  }
  console.log('Contenido del archivo:');
  console.log(data);
});