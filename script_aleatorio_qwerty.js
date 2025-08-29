const fs = require('fs');

const nombreDelArchivo = 'mi_texto.txt';

fs.readFile(nombreDelArchivo, 'utf8', (err, data) => {
  if (err) {
    console.error('Error al leer el archivo:', err);
    process.exit(1);
  }
  console.log('Contenido del archivo:');
  console.log(data);
});