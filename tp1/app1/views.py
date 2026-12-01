from urllib.request import Request
from django.shortcuts import render,redirect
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

        form = CommandeForm (request.POST)
        
        if form.is_valid():
            form.save()
            form = CommandeForm() #créer une instance de formulaire vierge
            mssg ="commande envoyée, vous pouvez saisir une autre"
            return render(request,"commande.html",{"form":form,"message":mssg})
    else:

        form = CommandeForm() #créer une instance de formulaire vierge
        mssg ="veuillez remplir tous les champs!"
        return render(request,"commande.html",{"form":form,"message":mssg})

def afficher_cmd (request):
        cmds=Commande.objects.all()
        return render(request,"CmdList.html",{"commandes":cmds})

def edit_cmd (request,pk ):
    cmd=Commande.objects.get(id=pk)
    if request.method == 'POST':
        form =CommandeForm(request.POST, instance=cmd)
        if form.is_valid():
            form.save()
            return redirect("CmdList") # Redirect to the CmdList URL.
    else:
        form=CommandeForm(instance=cmd) # Display a pre-filled form
    return render(request,'CmdEdit.html',{"form":form})
    