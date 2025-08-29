#!/usr/bin/env python3
"""
Скрипт для отправки электронной почты с использованием SMTP.
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import random
import string
import sys

def generate_random_string(length=10):
    """Генерирует случайную строку заданной длины."""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def send_email(sender_email, sender_password, recipient_email, subject, body, smtp_server="smtp.gmail.com", smtp_port=587):
    """
    Отправляет электронное письмо через SMTP-сервер.

    :param sender_email: Email отправителя
    :param sender_password: Пароль отправителя
    :param recipient_email: Email получателя
    :param subject: Тема письма
    :param body: Тело письма
    :param smtp_server: SMTP-сервер (по умолчанию smtp.gmail.com)
    :param smtp_port: Порт SMTP-сервера (по умолчанию 587)
    """
    # Создание сообщения
    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = recipient_email
    message["Subject"] = subject

    # Добавление тела письма
    message.attach(MIMEText(body, "plain"))

    try:
        # Создание безопасного контекста SSL
        context = ssl.create_default_context()

        # Подключение к серверу
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls(context=context)  # Включение шифрования TLS
        server.login(sender_email, sender_password)  # Аутентификация

        # Отправка письма
        text = message.as_string()
        server.sendmail(sender_email, recipient_email, text)
        server.quit()

        print("Письмо успешно отправлено!")

    except Exception as e:
        print(f"Ошибка при отправке письма: {e}")
        sys.exit(1)

if __name__ == "__main__":
    # Генерация случайного имени файла для демонстрации
    random_filename = generate_random_string(8) + ".txt"
    print(f"Сгенерировано случайное имя файла: {random_filename}")

    # Параметры для отправки email (замените на реальные данные)
    sender = "your_email@gmail.com"
    password = "your_password"
    recipient = "recipient_email@example.com"
    email_subject = "Тестовое сообщение"
    email_body = "Это тестовое сообщение отправлено с помощью Python скрипта."

    # Отправка email
    # send_email(sender, password, recipient, email_subject, email_body)
    
    # Примечание: Для использования раскомментируйте строку выше и введите реальные данные
    print("Для отправки email раскомментируйте соответствующую строку и введите реальные данные.")