from rest_framework import serializers
from .models import Customer, Order, OrderItem, Product, Category
from django.db.models import Prefetch

# ==========================================
# 1. THE Django ORM QUERY (Optimized)
# ==========================================
def get_optimized_customers():
    """
    By using 'prefetch_related' with 'Prefetch' and 'select_related', 
    we reduce this down to exactly 3 SQL queries regardless of the number of customers.
    1. Fetch all Customers
    2. Fetch all Orders matching those customers
    3. Fetch OrderItems (joining Product and Category via INNER JOIN) matching those Orders
    """
    customers = Customer.objects.prefetch_related(
        Prefetch(
            'orders', # 1-to-N from Customer to Order
            queryset=Order.objects.prefetch_related(
                Prefetch(
                    'order_items', # 1-to-N from Order to OrderItem
                    # use select_related for N-to-1 lookups (FKs) from OrderItem -> Product -> Category
                    queryset=OrderItem.objects.select_related('product', 'product__category')
                )
            )
        )
    ).all()
    
    return customers

# ==========================================
# 2. THE Django REST Framework SERIALIZERS
# ==========================================

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']

class ProductSerializer(serializers.ModelSerializer):
    # Nested representation of Category
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'category']

class OrderItemSerializer(serializers.ModelSerializer):
    # Nested representation of Product (which contains its Category)
    product = ProductSerializer(read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'quantity', 'price', 'product']

class OrderSerializer(serializers.ModelSerializer):
    # Nested representation of Order Items (Using related_name='order_items' on the Model)
    order_items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'status', 'total_amount', 'created_at', 'order_items']

class CustomerSerializer(serializers.ModelSerializer):
    # Nested representation of Orders
    orders = OrderSerializer(many=True, read_only=True)

    class Meta:
        model = Customer
        fields = ['id', 'first_name', 'last_name', 'email', 'created_at', 'orders']
