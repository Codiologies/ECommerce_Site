from django.shortcuts import render
from .models import PRODUCT, CONTACT
from math import ceil
from django.http import HttpResponse


def INDEX(request):
    # PRODUCTS = PRODUCT.objects.all()
    # print(PRODUCTS)
    # N = len(PRODUCTS)
    # SLIDES = N//4 + ceil((N/4) - (N//4))

    FULL_PRODUCT = []
    CATEGORY_PRODUCT = PRODUCT.objects.values('CATEGORY' , 'id')
    CATEGORIES = {ITEM['CATEGORY'] for ITEM in CATEGORY_PRODUCT}
    for SUB_CATEGORY in CATEGORIES:
        PROD = PRODUCT.objects.filter(CATEGORY = SUB_CATEGORY )
        N = len(PROD)
        SLIDES = N//4 + ceil((N/4) - (N//4))
        FULL_PRODUCT.append([PROD , range(1 , SLIDES) , SLIDES])

    # DICT = {'NO_OF_SLIDES': SLIDES, 'RANGE': range(1 , SLIDES), 'PRODUCT': PRODUCTS}
    # FULL_PRODUCT = [[PRODUCTS , range(1 , SLIDES) , SLIDES],
    #                 [PRODUCTS , range(1 , SLIDES) , SLIDES]]

    DICT = {'FULL_PRODUCT': FULL_PRODUCT}
    return render(request , 'SHOP/INDEX.HTML' , DICT)

def HOME(request):
    return render(request , 'SHOP/HOME.HTML')

def CONTACTS(request):
    if request.method =="POST":
        NAME = request.POST.get('NAME')
        EMAIL = request.POST.get('EMAIL')
        PHONE = request.POST.get('PHONE')
        DESC = request.POST.get('DESC')
       
        CONTACTS=CONTACT(NAME=NAME , EMAIL=EMAIL , PHONE=PHONE , DESC=DESC)
        CONTACTS.save()
    return render(request , 'SHOP/CONTACTS.HTML')

def TRACKER(request):
    return render(request , 'SHOP/TRACKER.HTML') 

def SEARCH(request):
    return render(request , 'SHOP/SEARCH.HTML')

def PRODUCT_VIEW(request , id):
    PRODUCTS = PRODUCT.objects.filter(id = id)
    
    # FETCH THE PRODUCT USING THE ID 
    return render(request , 'SHOP/PRODUCT_VIEW.HTML' , {'PRODUCTS':PRODUCTS[0]})

def CHECKOUT(request):
    return render(request , 'SHOP/CHECKOUT.HTML')






