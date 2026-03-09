from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin
from .models import BaseExchangeRate

# Safe unregister
try:
    admin.site.unregister(User)
except:
    pass

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    # ✅ ALL FIELDS FULLY EDITABLE
    readonly_fields = []  
    
    list_display = [
        'username', 'email', 'first_name', 'last_name', 
        'is_staff', 'is_superuser', 'is_active', 'date_joined'
    ]
    
    list_filter = ['is_staff', 'is_superuser', 'is_active', 'date_joined']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    
    # ✅ FULLY CUSTOMIZABLE FIELDSETS - NO READONLY
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email')}),
        ('Permissions', {'fields': ('is_staff', 'is_superuser', 'is_active', 'groups')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    # ✅ ENABLE PASSWORD CHANGES
    def get_fieldsets(self, request, obj=None):
        fieldsets = super().get_fieldsets(request, obj)
        return fieldsets
    
    # ✅ INLINE GROUPS
    filter_horizontal = ('groups', 'user_permissions')

@admin.register(BaseExchangeRate)
class BaseExchangeRateAdmin(admin.ModelAdmin):
    list_display = ('base_currency', 'last_updated')
    readonly_fields = ('last_updated',)
    fields = ('base_currency', 'rates', 'last_updated')
