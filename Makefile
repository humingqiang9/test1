# Простой Makefile для компиляции программы на C

# Компилятор
CC = gcc

# Флаги компиляции
CFLAGS = -Wall -Wextra -std=c99

# Имя целевой программы
TARGET = main

# Исходный файл
SOURCE = main.c

# Правило по умолчанию: сборка целевой программы
all: $(TARGET)

# Правило для сборки исполняемого файла из исходника
$(TARGET): $(SOURCE)
	$(CC) $(CFLAGS) -o $(TARGET) $(SOURCE)

# Правило для очистки артефактов сборки
clean:
	rm -f $(TARGET)

# Правило для запуска программы (для удобства)
run: $(TARGET)
	./$(TARGET)

.PHONY: all clean run