from django.db import models

# Create your models here.
class UserModel(models.Model):
    name = models.CharField(max_length =100)
    email = models.EmailField()
    phone = models.CharField(max_length= 10)
    password = models.TextField(max_length=220, default='')
    

    def __str__(self):
        return self.name