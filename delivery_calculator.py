# 1. Интерфейс стратегии
class DeliveryStrategy:
    def calculate(self, order_sum: float) -> float:
        pass

# 2. Конкретные стратегии
class RegularDelivery(DeliveryStrategy):
    def calculate(self, order_sum: float) -> float:
        # 300 руб + 5% от суммы
        return 300 + order_sum * 0.05

class ExpressDelivery(DeliveryStrategy):
    def calculate(self, order_sum: float) -> float:
        # 500 руб + 10% от суммы
        return 500 + order_sum * 0.10

class FreeDelivery(DeliveryStrategy):
    def calculate(self, order_sum: float) -> float:
        if order_sum >= 5000:
            return 0.0
        else:
            # Если не подходит под условие то обычную доставку
            return RegularDelivery().calculate(order_sum)

# 3. Контекст 
class Order:
    def __init__(self, sum: float, delivery_strategy: DeliveryStrategy):
        self.sum = sum
        self.delivery_strategy = delivery_strategy
    
    def get_total(self) -> float:
        delivery_cost = self.delivery_strategy.calculate(self.sum)
        return self.sum + delivery_cost
    
    def change_strategy(self, new_strategy: DeliveryStrategy):
        self.delivery_strategy = new_strategy

# 4. Демонстрация работы
if __name__ == "__main__":
    print("=" * 50)
    print("КАЛЬКУЛЯТОР СТОИМОСТИ ЗАКАЗА С ДОСТАВКОЙ")
    print("=" * 50)
    
    # Заказ на 3000 рублей
    order = Order(3000, RegularDelivery())
    print(f"\nЗаказ на сумму: {order.sum} руб")
    print(f"Стратегия: обычная доставка")
    print(f"Доставка: {order.delivery_strategy.calculate(order.sum)} руб")
    print(f"ИТОГО: {order.get_total()} руб")
    
    #  стратегию на экспресс
    order.change_strategy(ExpressDelivery())
    print(f"\nСтратегия: экспресс-доставка")
    print(f"Доставка: {order.delivery_strategy.calculate(order.sum)} руб")
    print(f"ИТОГО: {order.get_total()} руб")
    
    # Заказ на 6000 - бесплатная доставка
    order2 = Order(6000, FreeDelivery())
    print(f"\nЗаказ на сумму: {order2.sum} руб")
    print(f"Стратегия: бесплатная доставка (при заказе от 5000 руб)")
    print(f"Доставка: {order2.delivery_strategy.calculate(order2.sum)} руб")
    print(f"ИТОГО: {order2.get_total()} руб")
    
    print("\n" + "=" * 50)