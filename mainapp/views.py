from django.shortcuts import render, redirect
from django.contrib import messages
from .models import *
from adminapp.models import *
import random


# Create your views here.
def index(request):
    return render(request,'index.html')
def about(request):
    return render(request, 'about.html')
def contact(req):
    return render(req, 'contact.html')

def services(req):
    return render(req, 'services.html')




# views.py

def login(request):
    if request.method == 'POST':
        user_type = request.POST.get('user_type')
        username = request.POST.get('username')
        password = request.POST.get('password')

        if user_type == 'admin':
            try: 
                admin = AdminLogin.objects.get(username=username, password=password)
                request.session['admin_id'] = admin.id
                messages.success(request, 'Admin login successful!')
                return redirect('adminapp:adminhome')
            except AdminLogin.DoesNotExist:
                messages.error(request, 'Invalid Admin credentials')

        elif user_type == 'farmer':
            try:
                farmer = FarmerInfo.objects.get(Email=username, Password=password)
                request.session['farmer_id'] = farmer.FarmerID
                messages.success(request, 'Farmer login successful!')
                return redirect('farmerapp:farmerhome')
            except FarmerInfo.DoesNotExist:
                messages.error(request, 'Invalid Farmer credentials')

        elif user_type == 'merchant':
            try:
                merchant = MerchantInfo.objects.get(Email=username, Password=password)
                request.session['merchant_id'] = merchant.MerchantID
                messages.success(request, 'Merchant login successful!')
                return redirect('merchantapp:merchanthome')
            except MerchantInfo.DoesNotExist:
                messages.error(request, 'Invalid Merchant credentials')

    return render(request, 'login.html')

# def admin_dashboard(request):
#     return render(request, 'admin_dashboard.html')

# def farmer_dashboard(request):
#     return render(request, 'farmer_dashboard.html')

# def merchant_dashboard(request):
#     return render(request, 'merchant_dashboard.html')



def merchant_register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        contact_no = request.POST.get('contact_no')
        address = request.POST.get('address')
        password = request.POST.get('password')

        aadhar_no = request.POST.get('aadhar_no')
        pan_no = request.POST.get('pan_no')
        aadhar_copy = request.FILES.get('aadhar_copy')
        company_name = request.POST.get('company_name')
        gst_no = request.POST.get('gst_no')

        # ❌ Check if email is already registered or pending
        email_exists = MerchantInfo.objects.filter(Email=email).exists()
        pending_exists = MerchantRegisterRequest.objects.filter(email=email).exists()

        if email_exists or pending_exists:
            messages.error(request, "This email is already used in a registration or pending approval.")
            return redirect('merchant_register')

        MerchantRegisterRequest.objects.create(
            name=name,
            email=email,
            contact_no=contact_no,
            address=address,
            password=password,
            aadhar_no=aadhar_no,
            pan_no=pan_no,
            aadhar_copy=aadhar_copy,
            company_name=company_name,
            gst_no=gst_no
        )

        messages.success(request, "Registration request sent successfully! Wait for 1 hour for admin approval.")
        return redirect('merchant_register')

    return render(request, 'merchant_register.html')


def farmer_register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        contact_no = request.POST.get('contact_no')
        address = request.POST.get('address')
        password = request.POST.get('password')
        aadhar_no = request.POST.get('aadhar_no')
        aadhar_copy = request.FILES.get('aadhar_copy')
        total_land = request.POST.get('total_land')

        email_exists = FarmerInfo.objects.filter(Email=email).exists()
        pending_exists = FarmerRegisterRequest.objects.filter(email=email).exists()

        if email_exists or pending_exists:
            messages.error(request, "This email is already registered or pending approval.")
            return redirect('farmer_register')

        FarmerRegisterRequest.objects.create(
            name=name,
            email=email,
            contact_no=contact_no,
            address=address,
            password=password,
            aadhar_no=aadhar_no,
            aadhar_copy=aadhar_copy,
            total_land=total_land
        )

        messages.success(request, "Registration request sent successfully! Wait for 1 hour for admin approval.")
        return redirect('farmer_register')

    return render(request, 'farmer_register.html')



def contact(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        contact_no = request.POST['contact_no']
        subject = request.POST['subject']
        message = request.POST['message']

        Complaint.objects.create(
            name=name,
            email=email,
            contact_no=contact_no,
            subject=subject,
            message=message
        )
        messages.success(request, "Your complaint has been submitted.")
        return redirect('contact')

    return render(request, 'contact.html')
