from django.urls import path
from app.views import health

urlpatterns = [
    # ... path('admin/', admin.site.urls) ...
    path('api/health/', health),
]