from django.contrib import admin
from django.urls import path
from . import views

app_name = 'adminapp'

urlpatterns = [
    path('adminhome/', views.adminhome, name='adminhome'),
    path('approve_merchant/<int:merchant_id>/', views.approve_merchant, name='approve_merchant'),
    path('pending_merchants/', views.pending_merchants, name='pending_merchants'),
    path('view_all_merchants/', views.view_all_merchants, name='view_all_merchants'),
    path('delete-merchant/<str:merchant_id>/', views.delete_merchant, name='delete_merchant'),
    path('pending-farmers/', views.pending_farmers, name='pending_farmers'),
    path('approve-farmer/<int:farmer_id>/', views.approve_farmer, name='approve_farmer'),
    path('view-all-farmers/', views.view_all_farmers, name='view_all_farmers'),
    path('delete-farmer/<str:farmer_id>/', views.delete_farmer, name='delete_farmer'),
    path('delete-farmer-request/<int:farmer_id>/', views.delete_farmer_request, name='delete_farmer_request'),
    path('view-complaints/', views.view_complaints, name='view_complaints'),
    path('delete-complaint/<int:id>/', views.delete_complaint, name='delete_complaint'),
    path('admin/logout/', views.admin_logout, name='admin_logout'),
    path('delete-merchant-request/<int:merchant_id>/', views.delete_merchant_request, name='delete_merchant_request'),




    




]