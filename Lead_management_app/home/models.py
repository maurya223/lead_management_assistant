from django.db import models

# Create your models here.
class Lead(models.Model):
    status_choices = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('closed', 'Closed'),
    ]
    source_choices = [
        ('website','Website'),
        ('referal', 'Referal'),
        ('social_media', 'Social_Media'),
        ('other', 'Other')
    ]
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, unique=True)
    budget = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    status = models.CharField(max_length=20, choices=status_choices, default='new')
    source = models.CharField(max_length=20, choices=source_choices, default='other')
    note= models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name