# analytics/serializers.py

from rest_framework import serializers
from .models import SalesRecord

class SalesRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalesRecord
        # فیلدهایی که می خواهیم در API خروجی دهیم
        fields = ('id', 'product_name', 'sale_date', 'quantity', 'revenue', 'region')
