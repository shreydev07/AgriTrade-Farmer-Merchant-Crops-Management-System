from django.shortcuts import render,redirect
from adminapp.models import *
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import *



# Create your views here.

def farmerhome(request):
    if 'farmer_id' in request.session:
        return render(request, 'farmerhome.html')
    else:
        return redirect('login')
    
def farmer_profile(request):
    if 'farmer_id' in request.session:
        try:
            farmer = FarmerInfo.objects.get(FarmerID=request.session['farmer_id'])
            return render(request, 'farmer_profile.html', {'farmer': farmer})
        except FarmerInfo.DoesNotExist:
            # FarmerID not found, clear session and redirect
            request.session.flush()
            return redirect('login')
    else:
        return redirect('login')
    
def fchangepass(request):
    if 'farmer_id' in request.session:
        farmer = FarmerInfo.objects.get(FarmerID=request.session['farmer_id'])
        if request.method == 'POST':
            old_password = request.POST.get('old_password')
            new_password = request.POST.get('new_password')
            confirm_password = request.POST.get('confirm_password')

            if old_password != farmer.Password:
                messages.error(request, "Old password is incorrect.")
            elif new_password != confirm_password:
                messages.error(request, "New passwords do not match.")
            else:
                farmer.Password = new_password
                farmer.save()
                messages.success(request, "Password changed successfully!")
        return render(request, 'fchangepass.html')
    else:
        return redirect('login')
    


def add_product(request):
    if 'farmer_id' in request.session:
        if request.method == 'POST':
            name = request.POST.get('name')
            description = request.POST.get('description')
            price_per_kg = request.POST.get('price_per_kg')
            quantity_kg = request.POST.get('quantity_kg')

            farmer = FarmerInfo.objects.get(FarmerID=request.session['farmer_id'])

            Product.objects.create(
                farmer=farmer,
                name=name,
                description=description,
                price_per_kg=price_per_kg,
                quantity_kg=quantity_kg,
                is_listed=True
            )
            messages.success(request, "Product added successfully!")
            return redirect('farmerapp:my_products')

        return render(request, 'add_product.html')
    else:
        return redirect('login')
    
def my_products(request):
    if 'farmer_id' in request.session:
        farmer = FarmerInfo.objects.get(FarmerID=request.session['farmer_id'])
        products = Product.objects.filter(farmer=farmer)
        return render(request, 'my_products.html', {'products': products})
    else:
        return redirect('login')
    

def list_unlist_product(request, product_id):
    if 'farmer_id' in request.session:
        product = get_object_or_404(Product, id=product_id)
        product.is_listed = not product.is_listed
        product.save()
        if product.is_listed:
            messages.success(request, "Product listed successfully!")
        else:
            messages.success(request, "Product unlisted successfully!")
        return redirect('farmerapp:my_products')
    else:
        return redirect('login')
    
def delete_product(request, product_id):
    if 'farmer_id' in request.session:
        product = get_object_or_404(Product, id=product_id)
        product.delete()
        messages.success(request, "Product deleted successfully!")
        return redirect('farmerapp:my_products')
    else:
        return redirect('login')
    
def add_stock(request, product_id):
    if 'farmer_id' in request.session:
        product = get_object_or_404(Product, id=product_id)
        if request.method == 'POST':
            additional_stock = int(request.POST.get('additional_stock'))
            product.quantity_kg += additional_stock
            product.save()
            messages.success(request, "Stock updated successfully!")
            return redirect('farmerapp:my_products')
        return render(request, 'add_stock.html', {'product': product})
    else:
        return redirect('login')
    

def view_order_requests(request):
    if 'farmer_id' in request.session:
        farmer = FarmerInfo.objects.get(FarmerID=request.session['farmer_id'])
        orders = Order.objects.filter(farmer=farmer).order_by('-order_date')
        return render(request, 'view_order_requests.html', {'orders': orders})
    else:
        return redirect('login')
    


def approve_order(request, order_id):
    if 'farmer_id' in request.session:
        order = Order.objects.get(id=order_id)

        #  Check if already approved or rejected
        if order.status != 'Pending':
            messages.warning(request, "This order has already been processed.")
            return redirect('farmerapp:view_order_requests')

        product = order.product

        #  Double-check stock availability
        if order.quantity_ordered > product.quantity_kg:
            messages.error(request, "Not enough stock to approve this order.")
            return redirect('farmerapp:view_order_requests')

        #  Reduce stock now
        product.quantity_kg -= order.quantity_ordered
        product.save()

        #  Update order status
        order.status = "Approved"
        order.save()

        messages.success(request, "Order Approved Successfully!")
        return redirect('farmerapp:view_order_requests')
    else:
        return redirect('login')
    

def reject_order(request, order_id):
    if 'farmer_id' in request.session:
        order = Order.objects.get(id=order_id)
        order.status = "Rejected"
        order.save()
        messages.success(request, "Order Rejected Successfully!")
        return redirect('farmerapp:view_order_requests')
    else:
        return redirect('login')
    

def farmerlogout(request):
    request.session.flush()  # Clears all session data
    messages.success(request, "You have been logged out successfully.")
    return redirect('login') 


def farmer_edit_profile(request):
    if 'farmer_id' in request.session:
        farmer = FarmerInfo.objects.get(FarmerID=request.session['farmer_id'])
        if request.method == 'POST':
            farmer.Name = request.POST.get('name')
            farmer.Email = request.POST.get('email')
            farmer.Phone = request.POST.get('phone')
            farmer.Address = request.POST.get('address')
            farmer.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('farmerapp:farmer_profile')
        return render(request, 'farmer_edit_profile.html', {'farmer': farmer})
    else:
        return redirect('login')