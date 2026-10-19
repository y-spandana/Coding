class Product:
    def __init__(self, name, price, deal_price, rating):
        self.name = name
        self.price = price
        self.deal_price = deal_price
        self.you_save = price - deal_price
        self.rating = rating
        
    def display_product_details(self):
        print("Name: {}".format(self.name))
        print("Price: {}".format(self.price))
        print("Deal Price: {}".format(self.deal_price))
        print("You Save: {}".format(self.you_save))
        print("Rating: {}".format(self.rating))

    def get_deal_price(self):
        return self.deal_price

class ElectronicItem(Product):
    def __init__(self, name, price, deal_price, rating, warranty_in_months):
        super().__init__(name, price, deal_price, rating)
        self.warranty_in_months = warranty_in_months

    def display_product_details(self):
        super().display_product_details()
        print("warranty in Months: {}".format(self.warranty_in_months))

class GroceryItem(Product):
    def __init__(self, name, price, deal_price, rating, expiry_date):
        super().__init__(name, price, deal_price, rating)
        self.expiry_date = expiry_date
    
    def display_product_details(self):
        super().display_product_details()
        print("Expiry Date: {}".format(self.expiry_date))

class Laptop(ElectronicItem):
    def __init__(self, name, price, deal_price, rating, warranty_in_months, ram, storage):
        super().__init__(name, price, deal_price, rating, warranty_in_months)
        self.ram = ram
        self.storage = storage

    def display_product_details(self):
        super().display_product_details()
        print("Ram: {}".format(self.ram))
        print("Storage: {}".format(self.storage))

class Order:
    delivery_charges = {
        "Normal": 0,
        "Prime Delivery": 100
    }
    def __init__(self, delivery_method, delivery_address):
        self.items_in_cart = []
        self.delivery_method = delivery_method
        self.delivery_address = delivery_address

    def add_item(self, product, quantity):
        self.items_in_cart.append((product, quantity))

    def display_order_details(self):
        print("Delivery Method: {}".format(self.delivery_method))
        print("Delivery Address: {}".format(self.delivery_address))
        print("Products")
        print("------------------------")
        for product, quantity in self.items_in_cart:
            product.display_product_details()
            print("Quantity: {}".format(quantity))
            print("")
        print("------------------------")
        total_bill = self.get_total_bill()
        print("Total Bill: {}".format(total_bill))

    def display_total_bill(self):
        total_bill = 0
        for product, quantity in self.items_in_cart:
            price = product.get_deal_price() * quantity
            total_bill += price
        order_delivery_charges = Order.delivery_charges[self.delivery_method]
        total_bill = total_bill + order_delivery_charges
        print("Total Bill: {}".format(total_bill))
        return total_bill
    
    @classmethod
    def update_delivery_charges(cls, delivery_method, charges):
        cls.delivery_charges[delivery_method] = charges