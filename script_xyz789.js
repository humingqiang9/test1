const fs = require('fs');

const archivo = 'datos_de_ejemplo.txt';

fs.readFile(archivo, 'utf8', (error, contenido) => {
  if (error) {
    console.error('Hubo un error al leer el archivo:', error);
    process.exit(1);
  }

  console.log('Contenido del archivo "' + archivo + '":');
  console.log(contenido);
});