// Функция для вычисления суммы элементов массива
function sumArrayElements(arr) {
    // Проверка, является ли переданный аргумент массивом
    if (!Array.isArray(arr)) {
        throw new Error("Аргумент должен быть массивом");
    }

    // Используем метод reduce для суммирования элементов
    return arr.reduce((accumulator, currentValue) => {
        // Проверка, являются ли элементы числами
        if (typeof currentValue !== 'number' || isNaN(currentValue)) {
            throw new Error("Все элементы массива должны быть числами");
        }
        return accumulator + currentValue;
    }, 0); // Начальное значение аккумулятора 0
}

// Экспорт функции для использования в других модулях (например, в Node.js)
// Для использования в браузере эту строку можно удалить или закомментировать
module.exports = sumArrayElements;