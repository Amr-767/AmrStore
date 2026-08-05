from django.contrib import admin
from .models import Product
# Register your models here.

class productAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'description')
    search_fields = ('name', 'description')
    list_filter = ('category','price')
admin.site.register(Product, productAdmin)
admin.site.site_header = "AmrStore Admin"
admin.site.site_title = "AmrStore Admin Portal"
admin.site.index_title = "Welcome to AmrStore Admin Portal"