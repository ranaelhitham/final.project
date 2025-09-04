from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from .models import Order, OrderItem
from menu.models import Item

def order_list(request):
    orders = Order.objects.all()
    return render(request, 'orders/order_list.html', {'orders': orders})

def order_create(request):
    if request.method == 'POST':
        customer_name = request.POST['customer_name']
        phone = request.POST['phone']
        order = Order.objects.create(customer_name=customer_name, phone=phone)
        return redirect('order_detail', pk=order.pk)
    return render(request, 'orders/order_form.html')

def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk)
    items = order.orderitem_set.all()
    total = sum([oi.item.price * oi.quantity for oi in items])
    return render(request, 'orders/order_detail.html', {'order': order, 'items': items, 'total': total})

def order_add_item(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        item_id = request.POST['item']
        quantity = int(request.POST['quantity'])
        item = get_object_or_404(Item, pk=item_id)
        OrderItem.objects.create(order=order, item=item, quantity=quantity)
        return redirect('order_detail', pk=pk)
    items = Item.objects.all()
    return render(request, 'orders/order_add_item.html', {'order': order, 'items': items})

def order_delete(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        order.delete()
        return redirect('order_list')
    return render(request, 'orders/order_confirm_delete.html', {'order': order})
