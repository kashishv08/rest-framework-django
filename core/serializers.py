import decimal
from rest_framework import serializers
from .models import Product , Collection

# Create your models here.
class CollectionSerializer(serializers.ModelSerializer):
    total_products = serializers.IntegerField(read_only=True)

    # total_products = serializers.SerializerMethodField()
    class Meta:
        model = Collection
        fields = [
            'id', 'title', 'total_products',
        ]

    # def get_total_products(self, obj):
    #     return obj.product_set.count()


class ReadProductSerializer(serializers.ModelSerializer):
    collection = CollectionSerializer()
    unit_price = serializers.DecimalField(max_digits=6,decimal_places=2, source="price")

    price_with_gst = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = [
            'id',
            'title',
            'price',
            'description',
            'created_at',
            'updated_at',
            'price_with_gst',
            'unit_price',
            'collection'
        ]

    def get_price_with_gst(self, obj):
        return obj.price * decimal.Decimal(2.3)

class WriteProductSerialize(serializers.ModelSerializer):
    # title = serializers.CharField(max_length=255)
    # description = serializers.CharField()
    # price = serializers.DecimalField(max_digits=6, decimal_places=2)

    # collection = CollectionSerializer()
    # collection = serializers.StringRelatedField()
    
    collection = serializers.PrimaryKeyRelatedField(queryset=Collection.objects.all())
    unit_price = serializers.DecimalField(max_digits=6,decimal_places=2, source="price")
    price_with_gst = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = [
            'id',
            'title',
            'price',
            'description',
            'created_at',
            'updated_at',
            'price_with_gst',
            'unit_price',
            'collection'
        ]

    def get_price_with_gst(self, obj):
        return obj.price * decimal.Decimal(2.3)
        

    
