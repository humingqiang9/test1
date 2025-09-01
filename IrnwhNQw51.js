/**
 * Функция для вычисления суммы элементов массива.
 * @param {number[]} arr - Массив чисел.
 * @returns {number} Сумма всех элементов массива.
 */
function sumArray(arr) {
  if (!Array.isArray(arr)) {
    throw new Error('Аргумент должен быть массивом');
  }
  
  return arr.reduce((sum, current) => sum + current, 0);
}

// Пример использования:
// const numbers = [1, 2, 3, 4, 5];
// console.log(sumArray(numbers)); // Вывод: 15

module.exports = sumArray;