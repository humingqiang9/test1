#!/usr/bin/env python3

import sys
import logging
from thrift.transport import TSocket
from thrift.transport import TTransport
from thrift.protocol import TBinaryProtocol
from thrift.server import TServer

# Добавляем gen-py в путь Python, чтобы импортировать сгенерированные модули
sys.path.append('gen-py')

from order_service import OrderProcessor
from order_service.ttypes import *

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class OrderHandler:
    def __init__(self):
        self.log = {}
        logger.info("OrderHandler initialized")

    def submitOrder(self, order):
        logger.info(f"Received order: {order}")
        if order.total_amount <= 0:
            raise InvalidOrderException("Total amount must be positive")
        
        # Здесь обычно была бы логика сохранения в БД
        self.log[order.order_id] = order
        logger.info(f"Order {order.order_id} submitted successfully")

    def getOrder(self, order_id):
        logger.info(f"Fetching order: {order_id}")
        order = self.log.get(order_id)
        if order is None:
            raise InvalidOrderException(f"Order with ID {order_id} not found")
        return order

if __name__ == '__main__':
    handler = OrderHandler()
    processor = OrderProcessor.Processor(handler)
    transport = TSocket.TServerSocket(host='127.0.0.1', port=9090)
    tfactory = TTransport.TBufferedTransportFactory()
    pfactory = TBinaryProtocol.TBinaryProtocolFactory()

    server = TServer.TSimpleServer(processor, transport, tfactory, pfactory)
    
    logger.info("Starting the order server...")
    server.serve()