import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import random
import string

def generate_random_filename():
  """Генерирует случайное имя файла."""
  letters = string.ascii_lowercase
  return ''.join(random.choice(letters) for i in range(10)) + '.py'

def send_email(sender_email, sender_password, recipient_email, subject, body, smtp_server="smtp.gmail.com", smtp_port=587):
  """
  Отправляет email с помощью smtplib.

  Args:
    sender_email: Email отправителя.
    sender_password: Пароль или App Password отправителя.
    recipient_email: Email получателя.
    subject: Тема письма.
    body: Тело письма.
    smtp_server: Адрес SMTP сервера (по умолчанию для Gmail).
    smtp_port: Порт SMTP сервера (по умолчанию 587 для TLS).
  """
  try:
    # Создание объекта сообщения
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = recipient_email
    msg['Subject'] = subject

    # Добавление тела письма
    msg.attach(MIMEText(body, 'plain', 'utf-8'))

    # Подключение к серверу
    server = smtplib.SMTP(smtp_server, smtp_port)
    server.starttls() # Включение шифрования TLS
    server.login(sender_email, sender_password)

    # Отправка письма
    text = msg.as_string()
    server.sendmail(sender_email, recipient_email, text)
    server.quit()
    print("Email успешно отправлен!")
  except Exception as e:
    print(f"Ошибка при отправке email: {e}")

if __name__ == "__main__":
  # Генерация случайного имени файла и его вывод
  filename = generate_random_filename()
  print(f"Скрипт будет сохранен в файл с именем: {filename}")
  
  # Пример использования функции send_email (закомментирован для безопасности)
  # send_email(
  #     sender_email="ваш_email@gmail.com",
  #     sender_password="ваш_пароль_или_app_password",
  #     recipient_email="email_получателя@example.com",
  #     subject="Тестовое письмо",
  #     body="Привет! Это тестовое письмо, отправленное из Python скрипта."
  # )