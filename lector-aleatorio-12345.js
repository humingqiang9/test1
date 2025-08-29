const fs = require('fs');
const path = require('path');

// Ruta al archivo de texto
const rutaArchivo = path.join(__dirname, 'texto_ejemplo.txt');

// Leer el archivo de forma asíncrona
fs.readFile(rutaArchivo, 'utf8', (err, data) => {
  if (err) {
    console.error('Error al leer el archivo:', err);
    process.exit(1);
  }
  console.log('Contenido del archivo:');
  console.log(data);
});