from django.db import models
from django.utils import timezone

# Create your models here.

class category(models.Model):
    id          = models.AutoField(primary_key=True)
    cat_name    = models.CharField(max_length=50)

class ingredient(models.Model):
    id          = models.AutoField(primary_key=True)
    ing_name    = models.CharField(max_length=50)


class Product(models.Model) :
    id          = models.AutoField(primary_key=True)
    name        = models.CharField(max_length=50) 
    price       = models.CharField(max_length=20)
    created_at  = models.DateTimeField(auto_now=True)
    cat         = models.ForeignKey(category,on_delete=models.CASCADE)
    ing         = models.ManyToManyField(ingredient,related_name="prds")

class Commande(models.Model):
    Description_cmd = models.CharField(max_length=50)
    Date_cmd = models.DateField(default=timezone.now) #Par défaut, la date actuelle
    Produit_cmd = models.ForeignKey(Product, on_delete=models.CASCADE)
