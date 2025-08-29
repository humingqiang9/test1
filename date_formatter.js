/**
 * Formata uma data no padrão DD/MM/AAAA
 * @param {Date} date - Objeto Date a ser formatado
 * @returns {string} Data formatada no padrão DD/MM/AAAA
 */
function formatDateToDDMMYYYY(date) {
  const day = String(date.getDate()).padStart(2, '0');
  const month = String(date.getMonth() + 1).padStart(2, '0'); // Janeiro é 0!
  const year = date.getFullYear();
  return `${day}/${month}/${year}`;
}

/**
 * Gera uma string aleatória
 * @param {number} length - Tamanho da string aleatória
 * @returns {string} String aleatória
 */
function generateRandomString(length = 8) {
  const characters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
  let result = '';
  for (let i = 0; i < length; i++) {
    result += characters.charAt(Math.floor(Math.random() * characters.length));
  }
  return result;
}

/**
 * Formata a data atual e salva em um arquivo com nome aleatório
 * @returns {object} Informações sobre o arquivo salvo
 */
function formatAndSaveDate() {
  // Formata a data atual
  const formattedDate = formatDateToDDMMYYYY(new Date());
  
  // Gera um nome de arquivo aleatório
  const fileName = `date_${generateRandomString()}.txt`;
  
  // Cria o conteúdo do arquivo
  const fileContent = `Data formatada: ${formattedDate}\n`;
  
  // Em um ambiente Node.js, podemos salvar o arquivo
  // Para navegadores, isso seria feito de outra forma
  try {
    // Escreve o arquivo (Node.js)
    const fs = require('fs');
    fs.writeFileSync(fileName, fileContent);
    return {
      success: true,
      fileName: fileName,
      content: formattedDate,
      message: `Data salva com sucesso no arquivo: ${fileName}`
    };
  } catch (error) {
    // Em caso de erro (por exemplo, em um navegador), retorna os dados
    return {
      success: false,
      fileName: fileName,
      content: formattedDate,
      message: `Não foi possível salvar o arquivo: ${error.message}`
    };
  }
}

// Exemplo de uso
console.log(formatAndSaveDate());

// Exporta as funções para uso em outros arquivos (Node.js)
if (typeof module !== 'undefined' && module.exports) {
  module.exports = {
    formatDateToDDMMYYYY,
    generateRandomString,
    formatAndSaveDate
  };
}