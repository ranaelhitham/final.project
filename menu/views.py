from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from .models import Item

def item_list(request):
    items = Item.objects.all()
    return render(request, 'menu/item_list.html', {'items': items})

def item_create(request):
    if request.method == 'POST':
        name = request.POST['name']
        price = request.POST['price']
        description = request.POST.get('description', '')
        Item.objects.create(name=name, price=price, description=description)
        return redirect('item_list')
    return render(request, 'menu/item_form.html')

def item_update(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        item.name = request.POST['name']
        item.price = request.POST['price']
        item.description = request.POST.get('description', '')
        item.save()
        return redirect('item_list')
    return render(request, 'menu/item_form.html', {'item': item})

def item_delete(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('item_list')
    return render(request, 'menu/item_confirm_delete.html', {'item': item})
