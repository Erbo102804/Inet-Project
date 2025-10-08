from django.contrib import admin
from .models import Subscriber, NetworkEquipment, Payment

@admin.register(Subscriber)
class SubscriberAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'equipment_id', 'phone', 'monthly_fee', 'status', 'subscription_date')
    list_filter = ('status', 'subscription_date')
    search_fields = ('full_name', 'equipment_id', 'phone')

@admin.register(NetworkEquipment)
class NetworkEquipmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'location', 'ip_address', 'status', 'last_maintenance')
    list_filter = ('type', 'status')
    search_fields = ('name', 'location', 'ip_address')

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('subscriber', 'amount', 'payment_date', 'status')
    list_filter = ('status', 'payment_date')
    search_fields = ('subscriber__full_name', 'transaction_id')
