#!/bin/bash

# Скрипт для создания резервной копии файла
# Использование: ./backup_script.sh <имя_файла>

# Проверяем, передан ли аргумент
if [ $# -eq 0 ]; then
    echo "Ошибка: Не указан файл для резервного копирования."
    echo "Использование: $0 <имя_файла>"
    exit 1
fi

# Получаем имя файла из аргумента
FILE_TO_BACKUP="$1"

# Проверяем, существует ли файл
if [ ! -f "$FILE_TO_BACKUP" ]; then
    echo "Ошибка: Файл '$FILE_TO_BACKUP' не существует."
    exit 1
fi

# Получаем имя файла без пути
FILENAME=$(basename "$FILE_TO_BACKUP")

# Получаем путь к директории файла
FILEDIR=$(dirname "$FILE_TO_BACKUP")

# Создаем имя резервной копии с временной меткой
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
BACKUP_NAME="${FILEDIR}/${FILENAME}_backup_${TIMESTAMP}"

# Создаем резервную копию
cp "$FILE_TO_BACKUP" "$BACKUP_NAME"

# Проверяем, успешно ли создалась резервная копия
if [ $? -eq 0 ]; then
    echo "Резервная копия создана: $BACKUP_NAME"
else
    echo "Ошибка: Не удалось создать резервную копию."
    exit 1
fi