from django.urls import path 
from . import views

urlpatterns = [ 
    path('list_produits/',views.afficher_produits),
    path('search_product/',views.rechercher_produits),
    path('commander/',views.Commande_prd,name="commander"),
]