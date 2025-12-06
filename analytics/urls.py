# analytics/urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SalesRecordViewSet

# ساخت یک Router
router = DefaultRouter()
# ثبت کردن ViewSet ما با مسیر 'salesdata'
router.register(r'salesdata', SalesRecordViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
