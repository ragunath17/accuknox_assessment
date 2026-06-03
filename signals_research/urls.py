from django.contrib import admin
from django.urls import path
from signals_research.views import test_signals_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('test_signal/', test_signals_view, name='test_signal'),
]