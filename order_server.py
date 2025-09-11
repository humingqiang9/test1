#!/usr/bin/env python3

import sys
import glob
import hashlib
import random
import string
from concurrent.futures import ThreadPoolExecutor

# Добавляем путь к сгенерированному коду
sys.path.append('gen-py')

from order_service import OrderService
from order_service.ttypes import *

from thrift.transport import TSocket
from thrift.transport import TTransport
from thrift.protocol import TBinaryProtocol
from thrift.server import TServer


class OrderHandler:
    def __init__(self):
        self.orders = {}
        self.next_order_id = 1

    def createOrder(self, request):
        # Создаем новый заказ
        order = Order()
        order.id = self.next_order_id
        self.next_order_id += 1
        order.customer_name = request.customer_name
        order.items = request.items
        order.total_amount = request.total_amount
        order.status = "CREATED"
        
        # Сохраняем заказ
        self.orders[order.id] = order
        
        # Создаем ответ
        response = CreateOrderResponse()
        response.success = True
        response.message = "Order created successfully"
        response.order = order
        
        return response

    def getOrder(self, order_id):
        # Получаем заказ по ID
        if order_id not in self.orders:
            raise OrderException(error_code=404, message="Order not found")
        
        return self.orders[order_id]

    def updateOrderStatus(self, order_id, status):
        # Обновляем статус заказа
        if order_id not in self.orders:
            raise OrderException(error_code=404, message="Order not found")
        
        self.orders[order_id].status = status
        return True

    def getOrdersByCustomer(self, customer_name):
        # Получаем все заказы клиента
        customer_orders = []
        for order in self.orders.values():
            if order.customer_name == customer_name:
                customer_orders.append(order)
        
        return customer_orders


if __name__ == '__main__':
    handler = OrderHandler()
    processor = OrderService.Processor(handler)
    transport = TSocket.TServerSocket(host='127.0.0.1', port=9090)
    tfactory = TTransport.TBufferedTransportFactory()
    pfactory = TBinaryProtocol.TBinaryProtocolFactory()

    server = TServer.TThreadPoolServer(processor, transport, tfactory, pfactory)

    print('Starting the order service server...')
    server.serve()