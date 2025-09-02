// Función para validar un email
function validarEmail(email) {
  const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return re.test(email);
}

// Exportar la función para poder usarla en otros archivos
module.exports = validarEmail;