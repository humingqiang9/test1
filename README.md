# Formatador de Data JavaScript

Este projeto contém uma função JavaScript que formata datas no padrão DD/MM/AAAA e as salva em arquivos com nomes aleatórios.

## Estrutura do Projeto

- `date_formatter.js`: Contém as funções principais para formatação de datas e geração de nomes aleatórios
- `index.js`: Exemplo de uso principal que formata a data atual e salva em arquivo
- `example_usage.js`: Exemplos adicionais de como usar as funções
- `package.json`: Arquivo de configuração do Node.js

## Funções Disponíveis

### formatDateToDDMMYYYY(date)
Formata um objeto Date no padrão DD/MM/AAAA.

**Parâmetros:**
- `date`: Objeto Date a ser formatado

**Retorno:**
- String com a data formatada

### generateRandomString(length)
Gera uma string aleatória com o tamanho especificado.

**Parâmetros:**
- `length`: Tamanho da string a ser gerada (padrão: 8)

**Retorno:**
- String aleatória

### formatAndSaveDate()
Formata a data atual e salva em um arquivo com nome aleatório.

**Retorno:**
- Objeto com informações sobre o processo de salvamento

## Como Usar

1. Certifique-se de ter o Node.js instalado
2. Execute `node index.js` para rodar o exemplo principal
3. Execute `node example_usage.js` para ver exemplos adicionais

## Exemplos

```javascript
const { formatDateToDDMMYYYY, generateRandomString, formatAndSaveDate } = require('./date_formatter.js');

// Formatar data atual
const formattedDate = formatDateToDDMMYYYY(new Date());
console.log(formattedDate); // Ex: 29/08/2025

// Gerar string aleatória
const randomName = generateRandomString(10);
console.log(randomName); // Ex: aBcDeFgHiJ

// Formatar e salvar data
const result = formatAndSaveDate();
console.log(result.message); // Ex: Data salva com sucesso no arquivo: date_a1B2c3D4.txt
```