# analytics/views.py

from rest_framework import viewsets
from .models import SalesRecord
from .serializers import SalesRecordSerializer

# این ViewSet همه رکوردهای فروش را در قالب JSON ارائه می دهد
class SalesRecordViewSet(viewsets.ModelViewSet):
    queryset = SalesRecord.objects.all()
    serializer_class = SalesRecordSerializer

    # چون این API فقط برای دریافت داده (Read-Only) توسط Power BI است،
    # بهتر است قابلیت های غیر ضروری مثل حذف و ویرایش را محدود کنیم
    http_method_names = ['get', 'head'] 

