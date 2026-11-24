from django.shortcuts import render
from .models import *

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
    
def commander (request):
    if request.Method == 'POST' :
        form = CommandeForm (Request.Post)
        if form.is_valide():
            form.Save()
    