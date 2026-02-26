from django.contrib import admin
from .models import Prediction

@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ('user', 'crop_type', 'predicted_yield', 'profit', 'created_at')
    list_filter = ('crop_type', 'created_at', 'user')
    search_fields = ('user__username', 'crop_type')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('User Info', {'fields': ('user',)}),
        ('Environmental Factors', {'fields': ('rainfall', 'area')}),
        ('Soil Properties', {'fields': ('soil_n', 'soil_p', 'soil_k', 'soil_ph')}),
        ('Crop & Prediction', {'fields': ('crop_type', 'predicted_yield')}),
        ('Financial Analysis', {'fields': ('market_price', 'total_cost', 'profit')}),
        ('Timestamp', {'fields': ('created_at',)}),
    )
