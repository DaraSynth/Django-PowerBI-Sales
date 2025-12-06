
# analytics/models.py

from django.db import models

class SalesRecord(models.Model):
    # نام محصول یا دسته بندی
    product_name = models.CharField(max_length=100, verbose_name="نام محصول") 
    
    # تاریخ فروش
    sale_date = models.DateField(verbose_name="تاریخ فروش")
    
    # مقدار فروش به واحد (مثلاً تعداد)
    quantity = models.IntegerField(verbose_name="مقدار")
    
    # درآمد حاصل از این فروش
    revenue = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="درآمد (ریال/تومان)") 
    
    # شهر یا منطقه
    region = models.CharField(max_length=50, verbose_name="منطقه")

    class Meta:
        verbose_name = "رکورد فروش"
        verbose_name_plural = "رکوردهای فروش"
        ordering = ['-sale_date']

    def __str__(self):
        return f"{self.product_name} - {self.sale_date}"