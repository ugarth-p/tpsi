from django.urls import path 
from . import views

urlpatterns = [ 
    path('list_produits/',views.afficher_produits),
]