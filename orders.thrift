namespace py order_service

struct OrderItem {
  1: i32 product_id,
  2: string product_name,
  3: i32 quantity,
  4: double price_per_unit
}

struct Order {
  1: i64 order_id,
  2: string customer_name,
  3: list<OrderItem> items,
  4: double total_amount
}

exception InvalidOrderException {
  1: string message
}

service OrderProcessor {
  void submitOrder(1: Order order) throws (1: InvalidOrderException ex),
  Order getOrder(1: i64 order_id) throws (1: InvalidOrderException ex)
}