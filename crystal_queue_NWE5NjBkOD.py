import collections

class Crystal:
    """
    Класс Crystal для управления очередью (FIFO - First In, First Out).
    """

    def __init__(self):
        """Инициализирует пустую очередь."""
        self._queue = collections.deque()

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
            Элемент, который был первым добавлен в очередь.

        Raises:
            IndexError: Если очередь пуста.
        """
        if self.is_empty():
            raise IndexError("Невозможно извлечь элемент из пустой очереди.")
        return self._queue.popleft()

    def is_empty(self):
        """
        Проверяет, пуста ли очередь.

        Returns:
            bool: True, если очередь пуста, иначе False.
        """
        return len(self._queue) == 0

    def size(self):
        """
        Возвращает количество элементов в очереди.

        Returns:
            int: Количество элементов в очереди.
        """
        return len(self._queue)

    def peek(self):
        """
        Возвращает элемент из начала очереди, не удаляя его.

        Returns:
            Элемент в начале очереди.

        Raises:
            IndexError: Если очередь пуста.
        """
        if self.is_empty():
            raise IndexError("Невозможно посмотреть элемент в пустой очереди.")
        return self._queue[0]

    def __str__(self):
        """
        Возвращает строковое представление очереди.

        Returns:
            str: Строковое представление очереди.
        """
        return f"Crystal Queue({list(self._queue)})"

    def __repr__(self):
        """
        Возвращает официальное строковое представление объекта Crystal.
        """
        return f"Crystal({list(self._queue)})"