from urllib.request import Request

from django.shortcuts import render
from .models import *
from .forms import *

# Create your views here.

def afficher_produits(request): 
    produits = Product.objects.all()
    return render(request,"index.html",{"products":produits})

def rechercher_produits(request):
    query = request.GET.get('search', '')
    produits = Product.objects.filter(name__icontains=query) if query else Product.objects.none()
    niveau = 1

    if query and not produits:
        produits = Product.objects.filter(ing__ing_name__icontains=query).distinct()
        niveau = 2

    return render(request, 'search.html', {
        'query': query, 'products': produits, 'niveau': niveau
    })
    
def Commande_prd (request):
    if request.method == 'POST' :

        form = CommandeForm (Request.Post)
        
        if form.is_valide():
            form.Save()
            form = CommandeForm() #créer une instance de formulaire vierge
            mssg ="commande envoyée, vous pouvez saisir une autre"
            return render(request,"commande.html",{"form":form,"message":mssg})
    else:

        form = CommandeForm() #créer une instance de formulaire vierge
        mssg ="veuillez remplir tous les champs!"
        return render(request,"commande.html",{"form":form,"message":mssg})
