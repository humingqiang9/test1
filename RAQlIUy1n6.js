// Функция для вычисления суммы элементов массива
function sumArrayElements(arr) {
  // Проверка, является ли arr массивом
  if (!Array.isArray(arr)) {
    throw new Error('Входной параметр должен быть массивом');
  }

  // Используем метод reduce для суммирования элементов
  return arr.reduce((accumulator, currentElement) => {
    // Проверка, является ли элемент числом
    if (typeof currentElement !== 'number') {
      throw new Error('Все элементы массива должны быть числами');
    }
    return accumulator + currentElement;
  }, 0); // Начальное значение аккумулятора 0
}

// Экспорт функции для использования в других модулях (например, в Node.js)
// Для использования в браузере эту строку можно удалить или закомментировать
// module.exports = sumArrayElements;

// Примеры использования:
// const numbers = [1, 2, 3, 4, 5];
// console.log(sumArrayElements(numbers)); // Вывод: 15

// const emptyArray = [];
// console.log(sumArrayElements(emptyArray)); // Вывод: 0

// const mixedArray = [10, -5, 3.5, 2];
// console.log(sumArrayElements(mixedArray)); // Вывод: 10.5