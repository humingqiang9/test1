// example_usage.js
const { formatDateToDDMMYYYY, generateRandomString } = require('./date_formatter.js');

// Exemplo 1: Apenas formatar a data atual
const today = new Date();
const formattedDate = formatDateToDDMMYYYY(today);
console.log(`Data de hoje formatada: ${formattedDate}`);

// Exemplo 2: Formatar uma data específica
const specificDate = new Date(2023, 11, 25); // 25/12/2023 (mês é 0-indexado)
const formattedSpecificDate = formatDateToDDMMYYYY(specificDate);
console.log(`Data específica formatada: ${formattedSpecificDate}`);

// Exemplo 3: Gerar uma string aleatória
const randomStr = generateRandomString(12);
console.log(`String aleatória gerada: ${randomStr}`);