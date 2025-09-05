// Product.thrift - Thrift definition for a Product entity

namespace java com.example.product
namespace py product

/**
 * Product struct representing a product in an e-commerce system
 */
struct Product {
  1: required i32 id,
  2: required string name,
  3: optional string description,
  4: required double price,
  5: optional string category,
  6: optional list<string> tags,
  7: optional bool inStock = true,
  8: optional i32 quantity
}