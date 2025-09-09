// Класс Product для представления информации о продукте
class Product {
  id: number;
  name: string;
  price: number;

  constructor(id: number, name: string, price: number) {
    this.id = id;
    this.name = name;
    this.price = price;
  }

  // Метод для получения информации о продукте в виде строки
  getInfo(): string {
    return `ID: ${this.id}, Название: ${this.name}, Цена: ${this.price}`;
  }
}

// Пример использования класса
const product1 = new Product(1, "Ноутбук", 50000);
console.log(product1.getInfo());