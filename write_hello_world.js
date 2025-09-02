const fs = require('fs');
const crypto = require('crypto');

// Gera um nome de arquivo aleatório
const randomFileName = crypto.randomBytes(8).toString('hex') + '.txt';

// Conteúdo a ser escrito no arquivo
const content = 'Hello World';

// Escreve o conteúdo no arquivo
fs.writeFile(randomFileName, content, (err) => {
  if (err) {
    console.error('Erro ao escrever no arquivo:', err);
  } else {
    console.log(`Arquivo ${randomFileName} criado com sucesso!`);
  }
});