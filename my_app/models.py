from django.db import models
class std(models.Model):
    std_id=models.IntegerField(unique=True)
    std_name=models.CharField(max_length=30)
    
# Create your models here.
