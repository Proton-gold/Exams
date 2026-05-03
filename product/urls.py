from django.urls import path, include
from rest_framework import routers
from product import views

router = routers.DefaultRouter()
router.register('project', views.ProductsViewSet, basename='product')
urlpatterns = [
    path('', include(router.urls)),
]
