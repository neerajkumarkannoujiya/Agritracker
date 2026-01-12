# Register your models here.
from django.contrib import admin
from .models import Field, Crop

@admin.register(Field)
class FieldAdmin(admin.ModelAdmin):
    list_display = ('field_name', 'location', 'area_acres', 'soil_type')


@admin.register(Crop)
class CropAdmin(admin.ModelAdmin):
    list_display = ('crop_name', 'field', 'season', 'sowing_date')
