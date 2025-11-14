from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock_quantity = models.PositiveIntegerField()

    def __str__(self):
        return self.name


class Order(models.Model):
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50, default="Pending")

    # Relationship → One customer has many orders
    customer = models.ForeignKey(Customer, related_name="orders", on_delete=models.CASCADE)

    # Many-to-Many between Order and Products
    products = models.ManyToManyField(Product, related_name="orders")

    def __str__(self):
        return f"Order #{self.id} - {self.customer.name}"
