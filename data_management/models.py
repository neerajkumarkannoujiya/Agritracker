from django.db import models
from django.contrib.auth.models import User

class Field(models.Model):
    farmer = models.ForeignKey(User, on_delete=models.CASCADE)
    field_name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    area_acres = models.FloatField()
    soil_type = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.field_name


class Crop(models.Model):
    farmer = models.ForeignKey(User, on_delete=models.CASCADE)
    field = models.ForeignKey(Field, on_delete=models.CASCADE)
    crop_name = models.CharField(max_length=100)
    season = models.CharField(max_length=50)
    sowing_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.crop_name
