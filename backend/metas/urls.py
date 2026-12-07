from django.urls import path
from .views import metas_detalhe, metas_lista

urlpatterns = [
    path('metas/', metas_lista),  # com o 'api/' do config/urls.py, fica /api/metas/
    path('metas/<int:pk>/', metas_detalhe),
]
