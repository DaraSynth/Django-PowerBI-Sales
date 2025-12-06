
# Mehr/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # مسیر دسترسی به API ما
    path('api/v1/', include('analytics.urls')),
]