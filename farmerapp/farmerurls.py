from django.contrib import admin
from django.urls import path,include
from . import views

app_name= 'farmerapp'

urlpatterns = [   
    path('farmerhome/', views.farmerhome, name='farmerhome'),\
    path('farmer_profile/', views.farmer_profile, name='farmer_profile'),
    path('fchangepass/', views.fchangepass, name='fchangepass'),
    path('add-product/', views.add_product, name='add_product'),
    path('my-products/', views.my_products, name='my_products'),
    path('list-unlist-product/<int:product_id>/', views.list_unlist_product, name='list_unlist_product'),
    path('delete-product/<int:product_id>/', views.delete_product, name='delete_product'),
    path('add-stock/<int:product_id>/', views.add_stock, name='add_stock'),\
    path('view-order-requests/', views.view_order_requests, name='view_order_requests'),
    path('approve-order/<int:order_id>/', views.approve_order, name='approve_order'),
    path('reject-order/<int:order_id>/', views.reject_order, name='reject_order'),
    path('farmerlogout/', views.farmerlogout, name='farmerlogout'),
    path('farmer_profile/edit/', views.farmer_edit_profile, name='farmer_edit_profile'),

    

   ]