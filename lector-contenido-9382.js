const fs = require('fs');
const path = require('path');

// Definir la ruta del archivo a leer
const archivoParaLeer = path.join(__dirname, 'datos.txt');

// Leer el archivo de forma asíncrona
fs.readFile(archivoParaLeer, 'utf8', (err, data) => {
  if (err) {
    console.error('Error al leer el archivo:', err);
    return;
  }
  console.log('Contenido del archivo:');
  console.log(data);
});