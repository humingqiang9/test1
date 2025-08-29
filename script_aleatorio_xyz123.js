const fs = require('fs');
const path = './mi_archivo.txt';

fs.readFile(path, 'utf8', (err, data) => {
  if (err) {
    console.error('Error al leer el archivo:', err);
    return;
  }
  console.log('Contenido del archivo:');
  console.log(data);
});