// OrderProcessingService.thrift

namespace java com.example.order
namespace py order_processing

// Структура для представления заказа
struct Order {
  1: i32 orderId,
  2: string customerName,
  3: list<string> items,
  4: double totalAmount,
  5: string status,
}

// Структура для результата обработки
struct ProcessResult {
  1: bool success,
  2: string message,
  3: i32 processedOrderId,
}

// Исключение для недостатка товара
exception InsufficientStockException {
  1: string message,
  2: string item,
  3: i32 requestedQuantity,
  4: i32 availableQuantity,
}

// Исключение для недействительного заказа
exception InvalidOrderException {
  1: string message,
  2: i32 orderId,
}

// Сервис обработки заказов
service OrderProcessingService {
  // Создание нового заказа
  ProcessResult createOrder(1: Order order) throws (1: InvalidOrderException ex1),
  
  // Получение информации о заказе
  Order getOrder(1: i32 orderId) throws (1: InvalidOrderException ex1),
  
  // Обновление статуса заказа
  ProcessResult updateOrderStatus(1: i32 orderId, 2: string newStatus) throws (1: InvalidOrderException ex1),
  
  // Обработка заказа (проверка наличия товара, резервирование и т.д.)
  ProcessResult processOrder(1: i32 orderId) throws (1: InvalidOrderException ex1, 2: InsufficientStockException ex2),
  
  // Отмена заказа
  ProcessResult cancelOrder(1: i32 orderId) throws (1: InvalidOrderException ex1),
}