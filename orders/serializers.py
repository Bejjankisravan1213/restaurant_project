from rest_framework import serializers
from .models import Order

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ["id", "customer_name", "items", "status"]
        read_only_fields = ["id"]

    def update(self, instance, validated_data):
        new_status = validated_data.get("status", instance.status)
        if not instance.can_update_status(new_status):
            raise serializers.ValidationError(
                {"status": f"Cannot jump from {instance.status} → {new_status}"}
            )
        instance.status = new_status
        instance.save()
        return instance
