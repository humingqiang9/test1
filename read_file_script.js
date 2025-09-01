const fs = require('fs');

// Nombre del archivo a leer (puedes cambiarlo)
const filename = 'mi_archivo.txt';

// Leer el archivo de forma asíncrona
fs.readFile(filename, 'utf8', (err, data) => {
  if (err) {
    console.error(`Error al leer el archivo ${filename}:`, err);
    return;
  }
  console.log(`Contenido del archivo ${filename}:`);
  console.log(data);
});