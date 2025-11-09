from django.db import models

# Create your models here.
class Destination(models.Model) : 
    #id:int --> because in DB it will automatically create a primary key for you
    name = models.CharField(max_length=100)
    img = models.ImageField(upload_to='pics')
    desc = models.TextField()
    price = models.IntegerField()
    offer  = models.BooleanField(default=False)
