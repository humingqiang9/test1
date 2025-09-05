import random
import string

class Crystal:
    """
    Класс Crystal для управления очередью (FIFO - First In, First Out).
    """

    def __init__(self):
        """Инициализирует пустую очередь."""
        self._queue = []

    def enqueue(self, item):
        """
        Добавляет элемент в конец очереди.

        Args:
            item: Элемент для добавления в очередь.
        """
        self._queue.append(item)

    def dequeue(self):
        """
        Удаляет и возвращает элемент из начала очереди.

        Returns:
            Элемент из начала очереди.

        Raises:
            IndexError: Если очередь пуста.
        """
        if self.is_empty():
            raise IndexError("Невозможно извлечь элемент из пустой очереди.")
        return self._queue.pop(0)

    def peek(self):
        """
        Возвращает элемент из начала очереди без его удаления.

        Returns:
            Элемент из начала очереди.

        Raises:
            IndexError: Если очередь пуста.
        """
        if self.is_empty():
            raise IndexError("Невозможно посмотреть элемент в пустой очереди.")
        return self._queue[0]

    def is_empty(self):
        """
        Проверяет, пуста ли очередь.

        Returns:
            True, если очередь пуста, иначе False.
        """
        return len(self._queue) == 0

    def size(self):
        """
        Возвращает количество элементов в очереди.

        Returns:
            Количество элементов в очереди.
        """
        return len(self._queue)

    def __str__(self):
        """
        Возвращает строковое представление очереди.

        Returns:
            Строковое представление очереди.
        """
        return f"Crystal Queue: {self._queue}"


# Пример использования класса Crystal
if __name__ == "__main__":
    # Создание экземпляра очереди
    q = Crystal()
    print(q)

    # Добавление элементов
    q.enqueue("Element 1")
    q.enqueue("Element 2")
    q.enqueue("Element 3")
    print("После добавления элементов:", q)

    # Просмотр первого элемента
    print("Первый элемент:", q.peek())

    # Извлечение элементов
    print("Извлечен:", q.dequeue())
    print("Извлечен:", q.dequeue())
    print("После извлечения элементов:", q)

    # Проверка размера и пустоты
    print("Размер очереди:", q.size())
    print("Очередь пуста?", q.is_empty())

    # Извлечение последнего элемента
    print("Извлечен:", q.dequeue())
    print("После извлечения всех элементов:", q)
    print("Очередь пуста?", q.is_empty())

    # Попытка извлечь из пустой очереди
    try:
        q.dequeue()
    except IndexError as e:
        print("Ошибка:", e)