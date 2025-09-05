#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Пример использования Thrift сервиса для обработки заказов
"""

import sys
import os

# Добавляем путь к сгенерированному коду
sys.path.append(os.path.join(os.path.dirname(__file__), 'generated'))

try:
    # Импортируем сгенерированные классы
    from order_processing import OrderProcessingService
    from order_processing.ttypes import *
    
    print("Thrift Order Processing Service example")
    print("Successfully imported generated Thrift classes")
    
    # Пример создания заказа
    order = Order(
        orderId=1001,
        customerName="John Doe",
        items=["item1", "item2", "item3"],
        totalAmount=99.99,
        status="created"
    )
    
    print(f"Created order example: {order}")
    
except Exception as e:
    print(f"Error importing Thrift classes: {e}")

if __name__ == "__main__":
    pass