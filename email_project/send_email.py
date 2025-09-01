import smtplib
import random
import string
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def generate_random_filename():
  """Gera um nome de arquivo aleatório."""
  letters = string.ascii_lowercase
  return ''.join(random.choice(letters) for i in range(10)) + '.txt'

def send_email(sender_email, sender_password, recipient_email, subject, body):
  """Envia um email usando smtplib."""
  # Cria a mensagem
  msg = MIMEMultipart()
  msg['From'] = sender_email
  msg['To'] = recipient_email
  msg['Subject'] = subject

  # Adiciona o corpo do email
  msg.attach(MIMEText(body, 'plain'))

  try:
    # Conecta ao servidor SMTP (exemplo para Gmail)
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls() # Habilita criptografia
    server.login(sender_email, sender_password)

    # Envia o email
    text = msg.as_string()
    server.sendmail(sender_email, recipient_email, text)
    server.quit()
    print("Email enviado com sucesso!")
  except Exception as e:
    print(f"Erro ao enviar email: {e}")

def save_code_to_file(filename, code):
  """Salva o código em um arquivo."""
  with open(filename, 'w') as f:
    f.write(code)
  print(f"Código salvo em: {filename}")

# --- Exemplo de uso ---
if __name__ == "__main__":
  # Substitua por suas credenciais e detalhes do email
  sender_email = "seu_email@gmail.com"
  sender_password = "sua_senha" # Considere usar variáveis de ambiente para segurança
  recipient_email = "email_destinatario@example.com"
  subject = "Assunto do Email"
  body = "Este é o corpo do email enviado pelo script Python."

  # Envia o email
  send_email(sender_email, sender_password, recipient_email, subject, body)

  # Gera um nome de arquivo aleatório e salva o próprio código
  random_filename = generate_random_filename()
  with open(__file__, 'r') as f:
    script_code = f.read()
  save_code_to_file(random_filename, script_code)
