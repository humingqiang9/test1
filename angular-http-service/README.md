# Angular HTTP Service

Этот проект демонстрирует создание сервиса для работы с HTTP в Angular.

## Сервис DataService

Сервис `DataService` предоставляет методы для получения данных через HTTP:

- `getData()` - получает список элементов
- `getDataById(id)` - получает элемент по ID

Сервис использует `HttpClient` для выполнения HTTP-запросов к API `jsonplaceholder.typicode.com`.

## Установка зависимостей

```bash
npm install
```

## Запуск приложения

```bash
ng serve
```

После запуска приложение будет доступно по адресу `http://localhost:4200/`.