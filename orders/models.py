from django.db import models

class Order(models.Model):
    STATUS_CHOICES = [
        ("Pending", "Pending"),
        ("Preparing", "Preparing"),
        ("Ready", "Ready"),
        ("Served", "Served"),
    ]

    customer_name = models.CharField(max_length=100)
    items = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Pending")

    def can_update_status(self, new_status):
        order_flow = ["Pending", "Preparing", "Ready", "Served"]
        current_index = order_flow.index(self.status)
        new_index = order_flow.index(new_status)
        return new_index == current_index + 1

    def __str__(self):
        return f"{self.customer_name} - {self.status}"
