from typing import List, Optional


class Product:
    def __init__(self, name: str, description: str, price: float, quantity: int):
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity


class Category:
    # Атрибуты класса — общий состояние, доступное через Category
    total_categories: int = 0                 # общее число созданных категорий
    total_products_across_categories: int = 0  # суммарное число продуктов во всех категориях

    def __init__(self, name: str, description: str = "", products: Optional[List[Product]] = None):
        # Доступность сохраненной информации через self:
        self.name = name
        self.description = description
        self.products: List[Product] = products if products is not None else []

        # Автоматическое заполнение атрибутов класса Category
        # Увеличиваем счетчики на необходимые значения
        Category.total_categories += 1
        Category.total_products_across_categories += len(self.products)

        # Дополнительно можно обновлять счетчик при добавлении товаров позже
        # например, реализуя метод add_product, который будет увеличивать
        # Category.total_products_across_categories на 1 за каждый добавленный товар.

    def add_product(self, product: Product) -> None:
        # Добавление товара в конкретную категорию через экземпляр self
        self.products.append(product)

        # Обновление атрибута класса, суммирующего товары во всех категориях
        Category.total_products_across_categories += 1
