from django.db import models
from django.contrib.auth.models import User



STATUS_CHOICES = [
    ('income','Deposit'),
    ('expense','Withdraw')
]

 


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    balance = models.DecimalField(max_digits=10,decimal_places=2,default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.BooleanField(default=False)
    
    
class Tranzaction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    type = models.CharField(max_length=20,choices=STATUS_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title
    