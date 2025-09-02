import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import random
import string

def generate_random_filename(extension=".py"):
    """Gera um nome de arquivo aleatório com o comprimento especificado."""
    characters = string.ascii_letters + string.digits
    random_string = ''.join(random.choice(characters) for _ in range(10))
    return random_string + extension

def send_email(sender_email, sender_password, recipient_email, subject, body, smtp_server="smtp.gmail.com", smtp_port=587):
    """Envia um email usando smtplib."""
    # Criar a mensagem
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = recipient_email
    msg['Subject'] = subject

    # Adicionar o corpo do email
    msg.attach(MIMEText(body, 'plain'))

    try:
        # Conectar ao servidor SMTP
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls() # Habilitar criptografia
        server.login(sender_email, sender_password)

        # Enviar o email
        text = msg.as_string()
        server.sendmail(sender_email, recipient_email, text)
        server.quit()
        print("Email enviado com sucesso!")
    except Exception as e:
        print(f"Erro ao enviar email: {e}")

# Exemplo de uso (substitua pelos seus dados)
# sender_email = "seu_email@gmail.com"
# sender_password = "sua_senha"
# recipient_email = "email_destinatario@gmail.com"
# subject = "Assunto do Email"
# body = "Este é o corpo do email."

# send_email(sender_email, sender_password, recipient_email, subject, body)

# Gerar nome de arquivo aleatório e salvar o script
filename = generate_random_filename()
print(f"O script será salvo como: {filename}")

# Este é um exemplo. Na prática, você salvaria este próprio script.
# Para demonstração, vamos apenas criar um arquivo com o nome gerado.
with open(filename, 'w') as f:
    f.write("# Este é um script de exemplo gerado com nome aleatório.\n")