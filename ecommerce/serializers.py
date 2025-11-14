from rest_framework import serializers
from .models import Customer, Product, Order


# ---------------------------------------------
# CUSTOMER SERIALIZER
# ---------------------------------------------
class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['id', 'name', 'email', 'phone_number']


# ---------------------------------------------
# PRODUCT SERIALIZER
# ---------------------------------------------
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'name', 'price', 'stock_quantity']


# ---------------------------------------------
# ORDER SERIALIZER (PrimaryKey Input + Nested Output)
# ---------------------------------------------
class OrderSerializer(serializers.ModelSerializer):

    # WRITE — Accept customer ID
    customer = serializers.PrimaryKeyRelatedField(
        queryset=Customer.objects.all()
    )

    # WRITE — Accept product IDs
    products = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(),
        many=True
    )

    # READ — Nested customer output
    customer_detail = CustomerSerializer(source='customer', read_only=True)

    # READ — Show product names
    products_detail = serializers.StringRelatedField(
        source='products',
        many=True,
        read_only=True
    )

    class Meta:
        model = Order
        fields = [
            'id',
            'order_date',
            'status',

            # write-only fields
            'customer',
            'products',

            # read-only nested data
            'customer_detail',
            'products_detail'
        ]
