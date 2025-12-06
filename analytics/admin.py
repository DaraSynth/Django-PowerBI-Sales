# analytics/admin.py

from django.contrib import admin
from .models import SalesRecord

# تعریف کلاس سفارشی سازی برای نمایش در لیست ادمین
class SalesRecordAdmin(admin.ModelAdmin):
    # فیلدهایی که در لیست نمایش داده می شوند
    list_display = ('product_name', 'sale_date', 'region', 'revenue', 'quantity')
    
    # فیلدهایی که بر اساس آنها می توان جستجو کرد
    search_fields = ('product_name', 'region')
    
    # فیلترها در نوار کناری
    list_filter = ('sale_date', 'region')
    
    # فیلدهایی که می توان مستقیم از لیست آنها را ویرایش کرد
    list_editable = ('revenue', 'quantity') 

# 2. ثبت مدل با کلاس سفارشی سازی
admin.site.register(SalesRecord, SalesRecordAdmin)