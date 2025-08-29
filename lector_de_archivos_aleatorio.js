const fs = require('fs');

const nombreDelArchivo = 'archivo_de_prueba.txt';

fs.readFile(nombreDelArchivo, 'utf8', (err, data) => {
  if (err) {
    console.error(`Error al leer el archivo ${nombreDelArchivo}:`, err);
    return;
  }
  console.log(`Contenido de ${nombreDelArchivo}:`);
  console.log(data);
});