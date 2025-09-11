#!/usr/bin/env python3

import sys
sys.path.append('gen-py')

from order_service import OrderService
from order_service.ttypes import *

from thrift import Thrift
from thrift.transport import TSocket
from thrift.transport import TTransport
from thrift.protocol import TBinaryProtocol

def main():
    # Создаем соединение с сервером
    transport = TSocket.TSocket('127.0.0.1', 9090)
    transport = TTransport.TBufferedTransport(transport)
    protocol = TBinaryProtocol.TBinaryProtocol(transport)
    client = OrderService.Client(protocol)

    # Открываем соединение
    transport.open()

    # Создаем новый заказ
    print("Creating a new order...")
    request = CreateOrderRequest()
    request.customer_name = "John Doe"
    request.items = ["Product A", "Product B", "Product C"]
    request.total_amount = 150.75

    try:
        response = client.createOrder(request)
        print(f"Order created: {response.message}")
        print(f"Order ID: {response.order.id}")
        print(f"Order Status: {response.order.status}")
        order_id = response.order.id
    except OrderException as e:
        print(f"Error creating order: {e.message}")
        transport.close()
        return

    # Получаем заказ по ID
    print("\nGetting order by ID...")
    try:
        order = client.getOrder(order_id)
        print(f"Retrieved order for {order.customer_name}")
        print(f"Items: {', '.join(order.items)}")
        print(f"Total amount: ${order.total_amount}")
        print(f"Status: {order.status}")
    except OrderException as e:
        print(f"Error getting order: {e.message}")

    # Обновляем статус заказа
    print("\nUpdating order status...")
    try:
        success = client.updateOrderStatus(order_id, "SHIPPED")
        if success:
            print("Order status updated to SHIPPED")
    except OrderException as e:
        print(f"Error updating order status: {e.message}")

    # Проверяем обновленный заказ
    print("\nChecking updated order...")
    try:
        order = client.getOrder(order_id)
        print(f"Order status is now: {order.status}")
    except OrderException as e:
        print(f"Error getting order: {e.message}")

    # Получаем все заказы клиента
    print("\nGetting all orders for customer...")
    try:
        orders = client.getOrdersByCustomer("John Doe")
        print(f"Found {len(orders)} orders for John Doe")
        for order in orders:
            print(f"Order ID: {order.id}, Status: {order.status}, Total: ${order.total_amount}")
    except OrderException as e:
        print(f"Error getting orders: {e.message}")

    # Закрываем соединение
    transport.close()

if __name__ == '__main__':
    try:
        main()
    except Thrift.TException as e:
        print(f"Thrift exception: {e.message}")