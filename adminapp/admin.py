from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(MerchantInfo)
admin.site.register(MerchantRegisterRequest)
admin.site.register(FarmerInfo)
admin.site.register(FarmerRegisterRequest)

