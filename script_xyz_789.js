const fs = require('fs');

const archivo = 'datos.txt';

fs.readFile(archivo, 'utf8', (err, data) => {
  if (err) {
    console.error('Error al leer el archivo:', err);
    return;
  }
  console.log('Contenido del archivo "' + archivo + '":');
  console.log(data);
});