from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import ProductViewSet, NetworkNodeViewSet

app_name = 'electro'

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='products')
router.register(r'networknodes', NetworkNodeViewSet, basename='networknodes')

urlpatterns = [
    path('', include(router.urls)),
]
