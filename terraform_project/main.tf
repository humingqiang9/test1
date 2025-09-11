resource "aws_instance" "example_vm" {
  # Идентификатор AMI для Amazon Linux 2 в регионе us-east-1
  ami           = "ami-0c55b159cbfafe1d0"
  instance_type = "t2.micro"

  # Имя ключевой пары для SSH-доступа
  key_name = "my-key-pair"

  # Идентификатор группы безопасности
  vpc_security_group_ids = ["sg-0123456789abcdef0"]

  # Теги для идентификации ресурса
  tags = {
    Name = "Example-VM"
  }

  # Скрипт, выполняемый при запуске экземпляра
  user_data = <<-EOF
              #!/bin/bash
              yum update -y
              yum install -y httpd
              systemctl start httpd
              systemctl enable httpd
              echo "<h1>Hello from Terraform!</h1>" > /var/www/html/index.html
              EOF
}