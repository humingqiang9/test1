// fsharp_app_3cbf945b95.fs
// Программа для обработки списка чисел

// Функция для вычисления суммы списка чисел
let sumList lst =
    List.sum lst

// Функция для вычисления среднего значения списка чисел
let averageList lst =
    if List.isEmpty lst then
        0.0 // Возвращаем 0.0 для пустого списка, чтобы избежать деления на ноль
    else
        let sum = sumList lst
        let count = List.length lst
        float sum / float count

// Основная точка входа в программу
[<EntryPoint>]
let main argv =
    // Пример списка чисел для обработки
    let numbers = [1; 2; 3; 4; 5; 10; 15; 20]

    // Вычисляем сумму
    let totalSum = sumList numbers

    // Вычисляем среднее значение
    let average = averageList numbers

    // Выводим результаты
    printfn "Список чисел: %A" numbers
    printfn "Сумма чисел: %d" totalSum
    printfn "Среднее значение: %.2f" average

    // Завершаем программу
    0