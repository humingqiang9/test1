import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import sys

def send_email(sender_email, sender_password, recipient_email, subject, body, smtp_server="smtp.gmail.com", smtp_port=587):
    """
    Отправляет email с помощью smtplib.

    :param sender_email: Email отправителя
    :param sender_password: Пароль отправителя
    :param recipient_email: Email получателя
    :param subject: Тема письма
    :param body: Тело письма
    :param smtp_server: SMTP сервер (по умолчанию Gmail)
    :param smtp_port: Порт SMTP сервера (по умолчанию 587)
    """
    try:
        # Создание объекта сообщения
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient_email
        msg['Subject'] = subject

        # Добавление тела письма
        msg.attach(MIMEText(body, 'plain'))

        # Создание SMTP сессии
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()  # Включение шифрования TLS
        server.login(sender_email, sender_password)  # Аутентификация

        # Отправка письма
        text = msg.as_string()
        server.sendmail(sender_email, recipient_email, text)
        server.quit()
        print("Email успешно отправлен!")
        return True
    except Exception as e:
        print(f"Ошибка при отправке email: {e}")
        return False

if __name__ == "__main__":
    # Проверка аргументов командной строки
    if len(sys.argv) != 6:
        print("Использование: python script.py <sender_email> <sender_password> <recipient_email> <subject> <body>")
        sys.exit(1)
    
    # Получение данных из аргументов командной строки
    sender_email = sys.argv[1]
    sender_password = sys.argv[2]
    recipient_email = sys.argv[3]
    subject = sys.argv[4]
    body = sys.argv[5]
    
    # Отправка email
    success = send_email(sender_email, sender_password, recipient_email, subject, body)
    if success:
        sys.exit(0)
    else:
        sys.exit(1)