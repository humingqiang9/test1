/**
 * Функция для вычисления суммы элементов массива.
 * @param {number[]} arr - Массив чисел.
 * @returns {number} Сумма всех элементов массива.
 */
function sumArray(arr) {
  let sum = 0;
  for (let i = 0; i < arr.length; i++) {
    sum += arr[i];
  }
  return sum;
}

// Пример использования:
// const numbers = [1, 2, 3, 4, 5];
// console.log(sumArray(numbers)); // Выведет: 15