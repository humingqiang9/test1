import smtplib
import secrets
import string
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def generate_random_filename(length=10):
    """Генерирует случайное имя файла"""
    alphabet = string.ascii_letters + string.digits
    filename = ''.join(secrets.choice(alphabet) for _ in range(length))
    return filename + ".py"

def send_email(sender_email, sender_password, recipient_email, subject, body, smtp_server="smtp.gmail.com", smtp_port=587):
    """Отправляет email с помощью smtplib"""
    # Создание объекта сообщения
    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = recipient_email
    message["Subject"] = subject

    # Добавление тела сообщения
    message.attach(MIMEText(body, "plain"))

    try:
        # Подключение к серверу SMTP
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()  # Включение шифрования TLS
        server.login(sender_email, sender_password)  # Аутентификация
        
        # Отправка email
        text = message.as_string()
        server.sendmail(sender_email, recipient_email, text)
        server.quit()
        
        print("Email успешно отправлен!")
    except Exception as e:
        print(f"Ошибка при отправке email: {e}")

if __name__ == "__main__":
    # Генерация случайного имени файла и его вывод
    random_filename = generate_random_filename()
    print(f"Скрипт сохранен как: {random_filename}")
    
    # Параметры для отправки email (нужно заменить реальными данными)
    sender_email = "ваш_email@gmail.com"
    sender_password = "ваш_пароль"
    recipient_email = "получатель@example.com"
    subject = "Тестовое сообщение"
    body = "Это тестовое сообщение от скрипта Python."
    
    # Отправка email
    send_email(sender_email, sender_password, recipient_email, subject, body)