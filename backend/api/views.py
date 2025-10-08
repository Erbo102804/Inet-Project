from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum, Count, Q
from .models import Subscriber, NetworkEquipment, Payment
from .serializers import (
    SubscriberSerializer, 
    NetworkEquipmentSerializer, 
    PaymentSerializer
)

class SubscriberViewSet(viewsets.ModelViewSet):
    queryset = Subscriber.objects.all()
    serializer_class = SubscriberSerializer
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class NetworkEquipmentViewSet(viewsets.ModelViewSet):
    queryset = NetworkEquipment.objects.all()
    serializer_class = NetworkEquipmentSerializer
    permission_classes = [IsAuthenticated]

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_stats(request):
    total_subscribers = Subscriber.objects.count()
    active_subscribers = Subscriber.objects.filter(status='active').count()
    total_equipment = NetworkEquipment.objects.count()
    active_equipment = NetworkEquipment.objects.filter(status='active').count()
    
    monthly_revenue = Payment.objects.filter(status='completed').aggregate(
        total=Sum('amount')
    )['total'] or 0
    
    monthly_expenses = 205000
    net_profit = monthly_revenue - monthly_expenses
    
    recent_subscribers = Subscriber.objects.order_by('-created_at')[:5]
    recent_payments = Payment.objects.select_related('subscriber').order_by('-payment_date')[:5]
    
    subscriber_serializer = SubscriberSerializer(recent_subscribers, many=True)
    payment_serializer = PaymentSerializer(recent_payments, many=True)
    
    return Response({
        'total_subscribers': total_subscribers,
        'active_subscribers': active_subscribers,
        'total_equipment': total_equipment,
        'active_equipment': active_equipment,
        'monthly_revenue': monthly_revenue,
        'monthly_expenses': monthly_expenses,
        'net_profit': net_profit,
        'recent_subscribers': subscriber_serializer.data,
        'recent_payments': payment_serializer.data,
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def network_status(request):
    equipment_by_type = NetworkEquipment.objects.values('type').annotate(
        total=Count('id'),
        active=Count('id', filter=Q(status='active'))
    )
    
    starlink_status = NetworkEquipment.objects.filter(type='starlink').values('status').annotate(count=Count('id'))
    router_status = NetworkEquipment.objects.filter(type='mikrotik').values('status').annotate(count=Count('id'))
    
    return Response({
        'equipment_by_type': list(equipment_by_type),
        'starlink_status': list(starlink_status),
        'router_status': list(router_status),
    })
