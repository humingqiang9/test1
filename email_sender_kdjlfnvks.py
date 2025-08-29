import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import random
import string

def generate_random_filename(length=10):
    """Генерирует случайное имя файла."""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length)) + ".py"

def send_email(sender_email, sender_password, recipient_email, subject, body, smtp_server="smtp.gmail.com", smtp_port=587):
    """
    Отправляет email с помощью smtplib.

    :param sender_email: Email отправителя
    :param sender_password: Пароль отправителя
    :param recipient_email: Email получателя
    :param subject: Тема письма
    :param body: Тело письма
    :param smtp_server: SMTP сервер (по умолчанию для Gmail)
    :param smtp_port: Порт SMTP сервера (по умолчанию 587 для TLS)
    """
    # Создание объекта сообщения
    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = recipient_email
    message["Subject"] = subject

    # Добавление тела письма
    message.attach(MIMEText(body, "plain"))

    try:
        # Подключение к серверу
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()  # Включение шифрования TLS
        server.login(sender_email, sender_password)  # Аутентификация
        
        # Отправка письма
        text = message.as_string()
        server.sendmail(sender_email, recipient_email, text)
        server.quit()
        print("Email успешно отправлен!")
    except Exception as e:
        print(f"Ошибка при отправке email: {e}")

if __name__ == "__main__":
    # Генерация случайного имени файла и вывод его на экран
    filename = generate_random_filename()
    print(f"Скрипт сохранен как: {filename}")
    
    # Пример использования функции send_email (закомментирован для безопасности)
    # send_email(
    #     sender_email="your_email@gmail.com",
    #     sender_password="your_password",
    #     recipient_email="recipient@example.com",
    #     subject="Тестовое сообщение",
    #     body="Привет! Это тестовое сообщение от скрипта на Python."
    # )