import Pyro5.api


class Product:
    """Product data returned by the remote service."""

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def to_dict(self):
        return {"name": self.name, "price": self.price}


@Pyro5.api.expose
class ProductService:
    """Remote operations exposed to Pyro5 clients."""

    def __init__(self):
        self._product = Product("Sample Product", 99.99)

    def get_product(self):
        return self._product.to_dict()

    def update_product(self, name, price):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Product name must not be empty.")
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            raise ValueError("Product price must be a number.")
        if price < 0:
            raise ValueError("Product price must not be negative.")

        self._product = Product(name.strip(), float(price))
        return self._product.to_dict()
