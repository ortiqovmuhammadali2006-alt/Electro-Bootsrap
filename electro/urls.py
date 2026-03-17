from django.urls import path
from .views import index, category_by_products, product_detail


urlpatterns = [
    path('', index, name='home'),
    path('category/<slug:category_slug>/', category_by_products, name='by_category'),
    path('product/<slug:slug>/', product_detail, name='detail_product')
]