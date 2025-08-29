import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import random
import string
import time

def generate_random_filename():
    """Генерирует случайное имя файла"""
    timestamp = str(int(time.time()))
    random_chars = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
    return f"email_script_{timestamp}_{random_chars}.py"

def send_email(sender_email, sender_password, receiver_email, subject, body, smtp_server="smtp.gmail.com", port=587):
    """
    Отправляет email с помощью smtplib
    
    Args:
        sender_email (str): Email отправителя
        sender_password (str): Пароль отправителя
        receiver_email (str): Email получателя
        subject (str): Тема письма
        body (str): Тело письма
        smtp_server (str): SMTP сервер (по умолчанию для Gmail)
        port (int): Порт SMTP сервера (по умолчанию 587 для TLS)
    """
    
    # Создаем сообщение
    message = MIMEMultipart("alternative")
    message["Subject"] = subject
    message["From"] = sender_email
    message["To"] = receiver_email
    
    # Добавляем текст в сообщение
    text_part = MIMEText(body, "plain")
    message.attach(text_part)
    
    # Создаем контекст SSL
    context = ssl.create_default_context()
    
    try:
        # Подключаемся к серверу
        server = smtplib.SMTP(smtp_server, port)
        server.starttls(context=context)  # Включаем TLS шифрование
        server.login(sender_email, sender_password)  # Авторизация
        
        # Отправляем email
        server.sendmail(sender_email, receiver_email, message.as_string())
        print("Email успешно отправлен!")
        
    except Exception as e:
        print(f"Ошибка при отправке email: {e}")
        
    finally:
        server.quit()  # Закрываем соединение

# Пример использования
if __name__ == "__main__":
    # Эти данные нужно заменить на реальные
    sender = "your_email@gmail.com"
    password = "your_password"
    receiver = "recipient@example.com"
    subject = "Тестовое сообщение"
    body = "Привет! Это тестовое сообщение отправлено с помощью Python скрипта."
    
    # Отправка email
    send_email(sender, password, receiver, subject, body)
    
    # Генерация случайного имени файла
    filename = generate_random_filename()
    print(f"Скрипт сохранен как: {filename}")