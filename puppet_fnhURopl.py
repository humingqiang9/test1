#!/usr/bin/env python3
"""
Скрипт для демонстрации работы класса Puppet.
"""

import sys
import os

# Добавляем путь к каталогу с файлом network_puppet_template.py
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Импортируем класс Puppet
from network_puppet_template import Puppet

def main():
    # Создаем экземпляр класса Puppet
    puppet = Puppet("eth0")
    
    # Демонстрируем настройку статического IP
    print("Настройка статического IP...")
    try:
        puppet.set_static_ip("192.168.1.100", "255.255.255.0", "192.168.1.1")
    except Exception as e:
        print(f"Ошибка: {e}")

    # Демонстрируем настройку DHCP
    print("\nНастройка DHCP...")
    try:
        puppet.set_dhcp()
    except Exception as e:
        print(f"Ошибка: {e}")
        
    # Получаем информацию об интерфейсе
    print("\nПолучение информации об интерфейсе...")
    try:
        info = puppet.get_interface_info()
        print(info)
    except FileNotFoundError:
        print("Команда 'ip' не найдена. Пропускаем этот шаг.")
    except Exception as e:
        print(f"Произошла ошибка при получении информации: {e}")

if __name__ == "__main__":
    main()