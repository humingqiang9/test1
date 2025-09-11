// Функция для суммирования списка целых чисел
def sumList(numbers: List[Int]): Int = {
  numbers.sum
}

// Альтернативная реализация с использованием fold
def sumListFold(numbers: List[Int]): Int = {
  numbers.fold(0)(_ + _)
}

// Пример использования
val exampleList = List(1, 2, 3, 4, 5)
println(s"Сумма элементов списка $exampleList равна ${sumList(exampleList)}")
println(s"Сумма элементов списка $exampleList (через fold) равна ${sumListFold(exampleList)}")