from django.contrib import admin
from .models import Contact

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'last_name', 'phone', 'email', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'last_name', 'phone', 'email']