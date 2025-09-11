<?php
// Проверяем, была ли отправлена форма методом POST
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    // Получаем данные из формы
    $name = htmlspecialchars(trim($_POST['name']));
    $email = htmlspecialchars(trim($_POST['email']));

    // Простая валидация данных
    if (empty($name) || empty($email)) {
        echo "Ошибка: Все поля обязательны для заполнения.";
    } elseif (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
        echo "Ошибка: Неверный формат email адреса.";
    } else {
        // Здесь можно добавить код для сохранения данных в базу данных
        // или отправки email администратору

        // Выводим сообщение об успешной отправке
        echo "Спасибо, " . $name . "! Ваша форма успешно отправлена.";
    }
} else {
    // Если форма не была отправлена, перенаправляем на index.html
    header("Location: index.html");
    exit();
}
?>