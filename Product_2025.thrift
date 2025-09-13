// Product.thrift - Thrift definition for a Product entity

namespace java com.example.product
namespace py product

/**
 * Product struct representing a product in an e-commerce system
 */
struct Product {
  1: required i32 id,                    // Unique product identifier
  2: required string name,               // Product name
  3: optional string description,        // Product description
  4: required double price,              // Product price in decimal format
  5: optional string category,           // Product category
  6: optional list<string> tags,         // Product tags for search/filtering
  7: optional map<string, string> attributes, // Additional product attributes (color, size, etc.)
  8: optional bool inStock = true,       // Stock status
  9: optional i32 quantity = 0,          // Available quantity
  10: optional string imageUrl,          // URL to product image
}