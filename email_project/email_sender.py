import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import random
import string


def generate_random_filename():
  """Gera um nome de arquivo aleatório com 8 caracteres e extensão .py."""
  characters = string.ascii_letters + string.digits
  random_string = ''.join(random.choice(characters) for i in range(8))
  return f"{random_string}.py"


def send_email(sender_email, sender_password, receiver_email, subject, body):
  """Envia um email usando SMTP."""
  # Configurações do servidor SMTP do Gmail
  smtp_server = "smtp.gmail.com"
  port = 587  # Para starttls

  # Cria uma mensagem multipart
  message = MIMEMultipart("alternative")
  message["Subject"] = subject
  message["From"] = sender_email
  message["To"] = receiver_email

  # Cria a parte do texto do email
  part = MIMEText(body, "plain")
  message.attach(part)

  # Cria um contexto SSL seguro
  context = ssl.create_default_context()

  try:
      # Conecta ao servidor
      server = smtplib.SMTP(smtp_server, port)
      server.ehlo() # Pode ser omitido
      server.starttls(context=context) # Protege a conexão
      server.ehlo() # Pode ser omitido
      server.login(sender_email, sender_password)
      # Envia o email
      server.sendmail(sender_email, receiver_email, message.as_string())
      print("Email enviado com sucesso!")
  except Exception as e:
      # Imprime qualquer erro que ocorrer
      print(f"Erro ao enviar email: {e}")
  finally:
      # Fecha a conexão
      server.quit()


if __name__ == "__main__":
  # --- Substitua essas informações pelas suas ---
  sender_email = "seu_email@gmail.com"
  sender_password = "sua_senha_ou_app_password"
  receiver_email = "email_do_destinatario@gmail.com"
  # ---------------------------------------------

  subject = "Teste de Script Python"
  body = "Este é um email enviado por um script Python!"

  # Gera um nome de arquivo aleatório
  filename = generate_random_filename()
  print(f"O script será salvo como: {filename}")

  # Salva o próprio script (ou outra string) com o nome gerado
  # Para este exemplo, vamos salvar um conteúdo de exemplo.
  script_content = "# Este é um arquivo salvo com nome aleatório.\nprint('Hello World!')\n"

  try:
      with open(filename, 'w') as f:
          f.write(script_content)
      print(f"Arquivo {filename} criado com sucesso!")
  except Exception as e:
      print(f"Erro ao criar o arquivo: {e}")

  # Para enviar o email, descomente as linhas abaixo e preencha as credenciais
  # send_email(sender_email, sender_password, receiver_email, subject, body)