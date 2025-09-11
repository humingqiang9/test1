// Замыкание Groovy для фильтрации списка
// Фильтруем список, оставляя только четные числа

def numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

// Создаем замыкание для проверки четности
def isEven = { it % 2 == 0 }

// Фильтруем список с помощью замыкания
def evenNumbers = numbers.findAll(isEven)

println "Исходный список: $numbers"
println "Отфильтрованный список (четные числа): $evenNumbers"

// Еще один пример замыкания - фильтрация строк по длине
def words = ["Groovy", "Java", "Python", "JavaScript", "C++"]

// Замыкание для проверки длины строки (больше 4 символов)
def isLongWord = { it.length() > 4 }

// Фильтруем список слов
def longWords = words.findAll(isLongWord)

println "\nИсходный список слов: $words"
println "Отфильтрованный список (длинные слова): $longWords"