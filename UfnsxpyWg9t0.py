import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(smtp_server, port, sender_email, sender_password, recipient_email, subject, body):
    """
    Отправляет email с помощью smtplib.

    :param smtp_server: SMTP сервер (например, 'smtp.gmail.com')
    :param port: Порт SMTP сервера (например, 587)
    :param sender_email: Email отправителя
    :param sender_password: Пароль или токен доступа отправителя
    :param recipient_email: Email получателя
    :param subject: Тема письма
    :param body: Тело письма
    """
    # Создание объекта сообщения
    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = recipient_email
    message["Subject"] = subject

    # Добавление тела письма
    message.attach(MIMEText(body, "plain"))

    # Создание SMTP сессии и отправка письма
    try:
        server = smtplib.SMTP(smtp_server, port)
        server.starttls()  # Включение шифрования TLS
        server.login(sender_email, sender_password)
        text = message.as_string()
        server.sendmail(sender_email, recipient_email, text)
        server.quit()
        print("Email успешно отправлен!")
    except Exception as e:
        print(f"Ошибка при отправке email: {e}")

# Пример использования (пожалуйста, замените значения на реальные перед запуском)
if __name__ == "__main__":
    # Настройки SMTP для Gmail
    SMTP_SERVER = "smtp.gmail.com"
    PORT = 587
    
    # Учетные данные (замените на реальные)
    SENDER_EMAIL = "your_email@gmail.com"
    SENDER_PASSWORD = "your_password_or_app_token"
    RECIPIENT_EMAIL = "recipient@example.com"
    
    # Данные письма
    SUBJECT = "Тестовое сообщение"
    BODY = "Привет! Это тестовое сообщение от скрипта Python."
    
    # Отправка email
    send_email(SMTP_SERVER, PORT, SENDER_EMAIL, SENDER_PASSWORD, RECIPIENT_EMAIL, SUBJECT, BODY)