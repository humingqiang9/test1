#!/usr/bin/env python3

import sys
from thrift import Thrift
from thrift.transport import TSocket
from thrift.transport import TTransport
from thrift.protocol import TBinaryProtocol

# Добавляем gen-py в путь Python
sys.path.append('gen-py')

from order_service import OrderProcessor
from order_service.ttypes import *

def main():
    # Создаем соединение с сервером
    transport = TSocket.TSocket('127.0.0.1', 9090)
    transport = TTransport.TBufferedTransport(transport)
    protocol = TBinaryProtocol.TBinaryProtocol(transport)
    client = OrderProcessor.Client(protocol)

    try:
        transport.open()

        # Создаем тестовый заказ
        item1 = OrderItem(product_id=101, product_name="Widget A", quantity=2, price_per_unit=15.50)
        item2 = OrderItem(product_id=202, product_name="Gadget B", quantity=1, price_per_unit=30.00)
        test_order = Order(
            order_id=12345,
            customer_name="Alice Smith",
            items=[item1, item2],
            total_amount=61.00
        )

        # Отправляем заказ на сервер
        print("Submitting order...")
        client.submitOrder(test_order)
        print("Order submitted successfully!")

        # Получаем заказ с сервера
        print("\nFetching order...")
        retrieved_order = client.getOrder(12345)
        print(f"Fetched order: {retrieved_order}")

        transport.close()

    except InvalidOrderException as e:
        print(f'Invalid order: {e.message}')
    except Thrift.TException as tx:
        print(f'Error: {tx.message}')

if __name__ == '__main__':
    main()