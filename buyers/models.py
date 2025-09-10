
from django.db import models
from django.conf import settings
from products.models import SubCategory

class ProductSubmission(models.Model):
    CATEGORY_CHOICES = (('VEG','Vegetables'), ('FRUIT','Fruits'))
    farmer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='submissions')
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    subcategory = models.ForeignKey(SubCategory, on_delete=models.CASCADE, related_name='submissions')
    price_per_unit = models.DecimalField(max_digits=10, decimal_places=2)
    quantity_available = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.subcategory} | ₹{self.price_per_unit} | {self.location}"

class Approval(models.Model):
    submission = models.OneToOneField(ProductSubmission, on_delete=models.CASCADE, related_name='approval')
    approved_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='approvals_done')
    is_active = models.BooleanField(default=True)
    approved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=['is_active']),
            models.Index(fields=['approved_at']),
        ]

    def __str__(self):
        return f"Approved {self.submission}"


