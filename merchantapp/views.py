from django.shortcuts import render,redirect, get_object_or_404
from adminapp.models import *
from django.contrib import messages
from farmerapp.models import *


# Create your views here.

def merchanthome(request):
    if 'merchant_id' in request.session:
        return render(request, 'merchanthome.html')
    else:
        return redirect('login')
    

def merchant_profile(request):
    if 'merchant_id' in request.session:
        try:
            merchant = MerchantInfo.objects.get(MerchantID=request.session['merchant_id'])
            return render(request, 'merchant_profile.html', {'merchant': merchant})
        except MerchantInfo.DoesNotExist:
            request.session.flush()
            return redirect('login')
    else:
        return redirect('login')
    
def mchangepass(request):
    if 'merchant_id' in request.session:
        merchant = MerchantInfo.objects.get(MerchantID=request.session['merchant_id'])
        if request.method == 'POST':
            old_password = request.POST.get('old_password')
            new_password = request.POST.get('new_password')
            confirm_password = request.POST.get('confirm_password')

            if old_password != merchant.Password:
                messages.error(request, "Old password is incorrect.")
            elif new_password != confirm_password:
                messages.error(request, "New passwords do not match.")
            else:
                merchant.Password = new_password
                merchant.save()
                messages.success(request, "Password changed successfully!")
        return render(request, 'mchangepass.html')
    else:
        return redirect('login')
    

def available_products(request):
    if 'merchant_id' in request.session:
        products = Product.objects.filter(is_listed=True, quantity_kg__gt=0)
        return render(request, 'available_products.html', {'products': products})
    else:
        return redirect('login')
    

def buy_product(request, product_id):
    if 'merchant_id' in request.session:
        product = get_object_or_404(Product, id=product_id)
        if request.method == 'POST':
            quantity = int(request.POST.get('quantity'))

            if quantity <= 0:
                messages.error(request, "Quantity must be positive.")
                return redirect('farmerapp:available_products')

            if quantity > product.quantity_kg:
                messages.error(request, "Insufficient stock.")
                return redirect('farmerapp:available_products')

            merchant = MerchantInfo.objects.get(MerchantID=request.session['merchant_id'])
            total = quantity * product.price_per_kg

            
            Order.objects.create(
                product=product,
                farmer=product.farmer,
                merchant=merchant,
                quantity_ordered=quantity,
                total_price=total,
                status='Pending'
            )

            messages.success(request, "Order placed successfully!")
            return redirect('merchantapp:my_orders')
        return redirect('merchantapp:available_products')
    else:
        return redirect('login')


def my_orders(request):
    if 'merchant_id' in request.session:
        merchant = MerchantInfo.objects.get(MerchantID=request.session['merchant_id'])
        orders = Order.objects.filter(merchant=merchant).order_by('-order_date')
        return render(request, 'my_orders.html', {'orders': orders})
    else:
        return redirect('login')
    

def merchant_logout(request):
    request.session.flush()  
    return redirect('login') 

 

def merchant_edit_profile(request):
    if 'merchant_id' in request.session:
        merchant = MerchantInfo.objects.get(MerchantID=request.session['merchant_id'])
        if request.method == 'POST':
            merchant.Name = request.POST.get('name')
            merchant.Email = request.POST.get('email')
            merchant.ContactNo = request.POST.get('contact_no')
            merchant.Address = request.POST.get('address')
            merchant.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('merchantapp:merchant_profile')
        return render(request, 'merchant_edit_profile.html', {'merchant': merchant})
    else:
        return redirect('login')
