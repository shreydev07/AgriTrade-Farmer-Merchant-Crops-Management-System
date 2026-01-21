
from django.urls import path
from . import views

app_name= 'merchantapp'

urlpatterns = [
   path('merchanthome/', views.merchanthome, name='merchanthome'),
   path('merchant_profile/', views.merchant_profile, name='merchant_profile'),
   path('mchangepass/', views.mchangepass, name='mchangepass'),
   path('available-products/', views.available_products, name='available_products'),
   path('buy-product/<int:product_id>/', views.buy_product, name='buy_product'),
   path('my-orders/', views.my_orders, name='my_orders'),
   path('merchant/logout/', views.merchant_logout, name='merchant_logout'),
   path('merchant_edit_profile/', views.merchant_edit_profile, name='merchant_edit_profile'),


   
   
   ]