// index.js
const { formatAndSaveDate } = require('./date_formatter.js');

console.log('Formatando data e salvando em arquivo com nome aleatório...');
const result = formatAndSaveDate();
console.log(result.message);

if (result.success) {
  console.log(`Arquivo criado: ${result.fileName}`);
  console.log(`Conteúdo: ${result.content}`);
}