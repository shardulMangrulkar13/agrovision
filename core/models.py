from django.db import models
from django.contrib.auth.models import User

class Prediction(models.Model):
    """Store crop yield predictions for each user"""
    CROP_CHOICES = [
        ('Wheat', 'Wheat'),
        ('Rice', 'Rice'),
        ('Maize', 'Maize'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='predictions')
    rainfall = models.FloatField()
    area = models.FloatField()
    soil_n = models.FloatField()
    soil_p = models.FloatField()
    soil_k = models.FloatField()
    soil_ph = models.FloatField()
    crop_type = models.CharField(max_length=20, choices=CROP_CHOICES)
    predicted_yield = models.FloatField()
    market_price = models.FloatField()
    total_cost = models.FloatField()
    profit = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.crop_type} - {self.created_at.strftime('%Y-%m-%d')}"
