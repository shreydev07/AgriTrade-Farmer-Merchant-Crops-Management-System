from mainapp.models import *
from django.core.mail import send_mail
from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import render,redirect
from .models import *
import random
from django.contrib import messages


# Create your views here.

def adminhome(request):
    if 'admin_id' in request.session:
        return render(request, 'adminhome.html')
    else:
        return redirect('login')
    



def pending_merchants(request):
    if 'admin_id' in request.session:
        pending_merchants = MerchantRegisterRequest.objects.all()
        return render(request, 'pending_merchants.html', {'pending_merchants': pending_merchants})
    else:
        return redirect('login')



def generate_unique_id(): 
    while True:
        new_id = random.randint(1000, 999999)
        if not MerchantInfo.objects.filter(MerchantID=new_id).exists():
            return new_id

def approve_merchant(request, merchant_id):
    if 'admin_id' in request.session:
        merchant_req = MerchantRegisterRequest.objects.get(id=merchant_id)

        # Generate unique merchant ID
        unique_merchant_id = generate_unique_id()

        # Create MerchantInfo record
        MerchantInfo.objects.create(
            MerchantID=unique_merchant_id,
            Name=merchant_req.name,
            Email=merchant_req.email,
            ContactNo=merchant_req.contact_no,
            Address=merchant_req.address,
            Password=merchant_req.password,
            AadharNo=merchant_req.aadhar_no,
            PanNo=merchant_req.pan_no,
            AadharCopy=merchant_req.aadhar_copy,
            CompanyName=merchant_req.company_name,
            GstNo=merchant_req.gst_no
        )

        # Send confirmation email to the merchant
        subject = 'Merchant Registration Approved'
        message = f'''
Dear {merchant_req.name},

Congratulations! Your registration as a merchant has been approved.

Your Merchant ID is: MER{unique_merchant_id}

You can now log in and start using our services.

Best regards,
Admin Team
'''
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [merchant_req.email],
            fail_silently=False,
        )

        # Delete request after approval
        merchant_req.delete()

        messages.success(request, "Merchant Approved Successfully!")
        return redirect('adminapp:pending_merchants')
    else:
        return redirect('login')



def view_all_merchants(request):
    if 'admin_id' in request.session:
        merchants = MerchantInfo.objects.all()
        return render(request, 'view_all_merchants.html', {'merchants': merchants})
    else:
        return redirect('login')
    


def delete_merchant(request, merchant_id):
    if 'admin_id' in request.session:
        try:
            merchant = MerchantInfo.objects.get(MerchantID=merchant_id)
            merchant.delete()
            messages.success(request, "Merchant deleted successfully!")
        except MerchantInfo.DoesNotExist:
            messages.error(request, "Merchant not found!")
        return redirect('adminapp:view_all_merchants')
    else:
        return redirect('login')
    





# Pending Farmers List
def pending_farmers(request):
    if 'admin_id' in request.session:
        pending_farmers = FarmerRegisterRequest.objects.all()
        return render(request, 'pending_farmers.html', {'pending_farmers': pending_farmers})
    else:
        return redirect('login')

# Approve Farmer

def generate_unique_id():
    while True:
        new_id = random.randint(1000, 999999)
        if not FarmerInfo.objects.filter(FarmerID=new_id).exists():
            return new_id

def approve_farmer(request, farmer_id):
    if 'admin_id' not in request.session:
        return redirect('login')

    # fetch the pending request
    farmer_req = get_object_or_404(FarmerRegisterRequest, id=farmer_id)

   

    # Generate unique farmer ID
    unique_farmer_id = generate_unique_id()

    # Create the FarmerInfo record
    FarmerInfo.objects.create(
        FarmerID=unique_farmer_id,
        Name=farmer_req.name,
        Email=farmer_req.email,
        ContactNo=farmer_req.contact_no,
        Address=farmer_req.address,
        Password=farmer_req.password,  # consider hashing!
    )

    # Send approval email
    subject = "Your Farmer Account Has Been Approved!"
    message = (
        f"Hello {farmer_req.name},\n\n"
        f"Congratulations! Your farmer account has been approved.\n"
        f"Your unique Farmer ID is: {unique_farmer_id}\n\n"
        "You can now log in and start using your dashboard.\n\n"
        "Best regards,\n"
        "The Admin Team"
    )
    from_email = settings.DEFAULT_FROM_EMAIL
    recipient_list = [farmer_req.email]

    try:
        send_mail(subject, message, from_email, recipient_list, fail_silently=False)
    except Exception as e:
        # log this exception in real code
        messages.warning(request, "Farmer approved but email failed to send.")

    # Delete the original request
    farmer_req.delete()

    messages.success(request, "Farmer approved and notified by email!")
    return redirect('adminapp:pending_farmers')




# View All Farmers
def view_all_farmers(request):
    if 'admin_id' in request.session:
        farmers = FarmerInfo.objects.all()
        return render(request, 'view_all_farmers.html', {'farmers': farmers})
    else:
        return redirect('login')

# Delete Farmer
def delete_farmer(request, farmer_id):
    if 'admin_id' in request.session:
        try:
            farmer = FarmerInfo.objects.get(FarmerID=farmer_id)
            farmer.delete()
            messages.success(request, "Farmer deleted successfully!")
        except FarmerInfo.DoesNotExist:
            messages.error(request, "Farmer not found!")
        return redirect('adminapp:view_all_farmers')
    else:
        return redirect('login')
    

def delete_farmer_request(request, farmer_id):
    if 'admin_id' in request.session:
        try:
            farmer_req = FarmerRegisterRequest.objects.get(id=farmer_id)
            farmer_req.delete()
            messages.success(request, "Farmer Request Deleted Successfully!")
        except FarmerRegisterRequest.DoesNotExist:
            messages.error(request, "Farmer Request Not Found!")
        return redirect('adminapp:pending_farmers')
    else:
        return redirect('login')



def view_complaints(request):
    complaints = Complaint.objects.all().order_by('-created_at')
    return render(request, 'view_complaints.html', {'complaints': complaints})

def delete_complaint(request, id):
    complaint = get_object_or_404(Complaint, id=id)
    complaint.delete()
    messages.success(request, "Complaint deleted successfully.")
    return redirect('view_complaints')


def admin_logout(request):
    request.session.flush()
    messages.success(request, "You have been logged out successfully.")
    return redirect('login')  



def delete_merchant_request(request, merchant_id):
    if 'admin_id' in request.session:
        merchant_req = get_object_or_404(MerchantRegisterRequest, id=merchant_id)
        merchant_req.delete()
        messages.success(request, "Merchant request deleted successfully.")
        return redirect('adminapp:pending_merchants')
    else:
        return redirect('login')
    








