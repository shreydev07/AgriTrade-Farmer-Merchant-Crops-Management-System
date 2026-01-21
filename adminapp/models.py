from django.db import models

# Create your models here.

class MerchantRegisterRequest(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    contact_no = models.CharField(max_length=15)
    address = models.TextField()
    password = models.CharField(max_length=100)

    aadhar_no = models.CharField(max_length=12)
    pan_no = models.CharField(max_length=10)
    aadhar_copy = models.FileField(upload_to='merchant_aadhar_copies/')
    company_name = models.CharField(max_length=150)
    gst_no = models.CharField(max_length=15)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# Real Merchant Table (after approval)
class MerchantInfo(models.Model):
    MerchantID = models.CharField(max_length=20, primary_key=True)
    Name = models.CharField(max_length=100)
    Email = models.EmailField()
    ContactNo = models.CharField(max_length=15)
    Address = models.TextField()
    Password = models.CharField(max_length=100)
    AadharNo = models.CharField(max_length=12)
    PanNo = models.CharField(max_length=10)
    AadharCopy = models.FileField(upload_to='merchant_aadhar_copies/')
    CompanyName = models.CharField(max_length=150)
    GstNo = models.CharField(max_length=15)

    def __str__(self):
        return self.Name



class FarmerRegisterRequest(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    contact_no = models.CharField(max_length=15)
    address = models.TextField()
    password = models.CharField(max_length=100)
    aadhar_no = models.CharField(max_length=12)
    aadhar_copy = models.FileField(upload_to='aadhar_copies/')
    total_land = models.DecimalField(max_digits=6, decimal_places=2, default=0.00, blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class FarmerInfo(models.Model):
    FarmerID = models.CharField(max_length=20, primary_key=True)
    Name = models.CharField(max_length=100)
    Email = models.EmailField()
    ContactNo = models.CharField(max_length=15)
    Address = models.TextField()
    Password = models.CharField(max_length=100)
    AadharNo = models.CharField(max_length=12)
    AadharCopy = models.FileField(upload_to='aadhar_copies/')
    total_land = models.DecimalField(max_digits=6, decimal_places=2, default=0.00, blank=True, null=True)

    def __str__(self):
        return self.Name


