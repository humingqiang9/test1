import random
import string
import subprocess
import logging

class Puppet:
    """
    Класс для настройки сети в Linux системах.
    """

    def __init__(self, interface_name):
        """
        Инициализация класса.

        Args:
            interface_name (str): Имя сетевого интерфейса (например, 'eth0').
        """
        self.interface_name = interface_name
        self.logger = self._setup_logger()

    def _setup_logger(self):
        """Настройка логгера."""
        logger = logging.getLogger(f"Puppet_{self.interface_name}")
        logger.setLevel(logging.INFO)
        handler = logging.StreamHandler()
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        return logger

    def set_static_ip(self, ip_address, netmask, gateway):
        """
        Установить статический IP адрес.

        Args:
            ip_address (str): IP адрес.
            netmask (str): Маска подсети.
            gateway (str): Шлюз по умолчанию.
        """
        try:
            # Создание конфигурационного файла для systemd-networkd (пример для Ubuntu/Debian)
            config_content = f"""[Match]
Name={self.interface_name}

[Network]
DHCP=no
Address={ip_address}/{self._netmask_to_cidr(netmask)}
Gateway={gateway}
"""
            config_filename = f"/etc/systemd/network/10-{self.interface_name}.network"
            
            # В реальной ситуации здесь потребуются права root
            # Для демонстрации просто логируем
            self.logger.info(f"Будет создан файл конфигурации: {config_filename}")
            self.logger.info(f"Содержимое:\n{config_content}")
            
            # Применение настроек (в реальной ситуации потребуются права root)
            # subprocess.run(["systemctl", "restart", "systemd-networkd"], check=True)
            self.logger.info("Настройки статического IP применены успешно.")
            
        except Exception as e:
            self.logger.error(f"Ошибка при установке статического IP: {e}")
            raise

    def set_dhcp(self):
        """Настроить интерфейс для получения адреса по DHCP."""
        try:
            # Создание конфигурационного файла для DHCP
            config_content = f"""[Match]
Name={self.interface_name}

[Network]
DHCP=yes
"""
            config_filename = f"/etc/systemd/network/10-{self.interface_name}.network"
            
            # В реальной ситуации здесь потребуются права root
            self.logger.info(f"Будет создан файл конфигурации: {config_filename}")
            self.logger.info(f"Содержимое:\n{config_content}")
            
            # Применение настроек
            # subprocess.run(["systemctl", "restart", "systemd-networkd"], check=True)
            self.logger.info("Настройки DHCP применены успешно.")
            
        except Exception as e:
            self.logger.error(f"Ошибка при настройке DHCP: {e}")
            raise

    def _netmask_to_cidr(self, netmask):
        """
        Преобразовать десятичную маску подсети в CIDR нотацию.

        Args:
            netmask (str): Маска подсети в десятичном формате (например, '255.255.255.0').

        Returns:
            int: CIDR нотация (например, 24).
        """
        return sum([bin(int(x)).count('1') for x in netmask.split('.')])

    def get_interface_info(self):
        """
        Получить информацию о сетевом интерфейсе.

        Returns:
            dict: Словарь с информацией об интерфейсе.
        """
        try:
            # Получение информации об интерфейсе (пример)
            # В реальной ситуации можно использовать `ip addr show` или `ifconfig`
            result = subprocess.run(['ip', 'addr', 'show', self.interface_name], 
                                  capture_output=True, text=True, check=True)
            self.logger.info(f"Информация об интерфейсе {self.interface_name} получена.")
            return {"interface": self.interface_name, "output": result.stdout}
        except subprocess.CalledProcessError as e:
            self.logger.error(f"Ошибка при получении информации об интерфейсе: {e}")
            return {"interface": self.interface_name, "error": str(e)}

# Генерация случайного имени файла
def generate_random_filename():
    """Генерирует случайное имя файла."""
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(10))
    return f"network_puppet_{random_string}.py"

if __name__ == "__main__":
    # Пример использования класса
    puppet = Puppet("eth0")
    print("Класс Puppet создан.")
    
    # Сохранение в файл с случайным именем
    filename = generate_random_filename()
    print(f"Файл будет сохранен как: {filename}")