import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import random
import string

def generate_random_filename(extension=".py"):
    """Генерирует случайное имя файла."""
    random_str = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    return f"email_script_{random_str}{extension}"

def send_email(sender_email, sender_password, recipient_email, subject, body, smtp_server="smtp.gmail.com", smtp_port=587):
    """
    Отправляет email используя smtplib.

    Args:
        sender_email (str): Email адрес отправителя.
        sender_password (str): Пароль или app-пароль отправителя.
        recipient_email (str): Email адрес получателя.
        subject (str): Тема письма.
        body (str): Тело письма.
        smtp_server (str): Адрес SMTP сервера.
        smtp_port (int): Порт SMTP сервера.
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

    except Exception as e:
        print(f"Ошибка при отправке email: {e}")

if __name__ == "__main__":
    # Пример использования. Замените эти данные на реальные.
    sender = "your_email@gmail.com"
    password = "your_app_password"
    recipient = "recipient@example.com"
    subj = "Тестовое письмо"
    message_body = "Привет! Это тестовое письмо, отправленное с помощью Python."

    # send_email(sender, password, recipient, subj, message_body)
    print("Скрипт готов. Раскомментируйте последнюю строку и введите свои данные для отправки письма.")

# Генерация случайного имени файла и сохранение
filename = generate_random_filename()
print(f"Скрипт будет сохранен в файл с именем: {filename}")
with open(filename, 'w') as f:
    f.write(open(__file__).read())