from rest_framework import serializers
from .models import Subscriber, NetworkEquipment, Payment

class SubscriberSerializer(serializers.ModelSerializer):
    created_by_name = serializers.CharField(source='created_by.get_full_name', read_only=True)
    
    class Meta:
        model = Subscriber
        fields = '__all__'
        read_only_fields = ('created_by', 'created_at', 'updated_at')

class NetworkEquipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = NetworkEquipment
        fields = '__all__'

class PaymentSerializer(serializers.ModelSerializer):
    subscriber_name = serializers.CharField(source='subscriber.full_name', read_only=True)
    
    class Meta:
        model = Payment
        fields = '__all__'
