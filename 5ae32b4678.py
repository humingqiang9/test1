#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт для отправки электронной почты с использованием SMTP
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(sender_email, sender_password, recipient_email, subject, body, smtp_server="smtp.gmail.com", smtp_port=587):
  """
  Отправляет электронное письмо через SMTP-сервер.

  Args:
    sender_email (str): Email отправителя.
    sender_password (str): Пароль от аккаунта отправителя.
    recipient_email (str): Email получателя.
    subject (str): Тема письма.
    body (str): Тело письма.
    smtp_server (str): Адрес SMTP-сервера (по умолчанию smtp.gmail.com).
    smtp_port (int): Порт SMTP-сервера (по умолчанию 587).

  Returns:
    bool: True, если письмо отправлено успешно, иначе False.
  """
  try:
    # Создание объекта сообщения
    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = recipient_email
    message["Subject"] = subject

    # Добавление тела письма
    message.attach(MIMEText(body, "plain", "utf-8"))

    # Создание сессии SMTP
    server = smtplib.SMTP(smtp_server, smtp_port)
    server.starttls()  # Включение шифрования TLS
    server.login(sender_email, sender_password)  # Аутентификация

    # Отправка письма
    text = message.as_string()
    server.sendmail(sender_email, recipient_email, text)
    server.quit()

    print("Письмо успешно отправлено!")
    return True

  except Exception as e:
    print(f"Ошибка при отправке письма: {e}")
    return False

# --- Пример использования ---
if __name__ == "__main__":
  # Укажите свои данные
  sender_email = "ваш_email@gmail.com"
  sender_password = "ваш_пароль"  # Использовать пароль приложения для Gmail
  recipient_email = "email_получателя@example.com"
  subject = "Тестовое письмо"
  body = "Привет! Это тестовое письмо, отправленное с помощью Python."

  # Отправка письма
  send_email(sender_email, sender_password, recipient_email, subject, body)