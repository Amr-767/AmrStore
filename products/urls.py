from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('add_product/', views.add_product, name='add_product'),
    path('products/', views.products, name='products'),
    path('product/<int:pk>/', views.product, name='product'),
]