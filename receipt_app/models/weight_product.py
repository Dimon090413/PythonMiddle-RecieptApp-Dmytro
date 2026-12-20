from receipt_app.models.product import Product

class WightProduct(Product):
    unit = "kg"

    def _convert_quantity(self, value: float):
        return round(float(value), 3)