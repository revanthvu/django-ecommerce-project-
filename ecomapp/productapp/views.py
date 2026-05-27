from django.http import HttpResponse
from django.shortcuts import render
from .models import productmodel, cart


# Create your views here.
def add_product(request):
    if request.method == 'POST':
        pid=request.POST.get('pid')
        pname=request.POST.get('pname')
        ptype=request.POST.get('ptype')
        pprice=request.POST.get('pprice')
        pquantity=request.POST.get('pquantity')
        data=productmodel.objects.create(
            pid=pid,
            pname=pname,
            ptype=ptype,
            pprice=pprice,
            pquantity=pquantity
        )
        return render(request, 'success.html',{"messages":"product added successfully"})
    return render(request, 'add_product.html')
def veiw_all_products(request):
    products=productmodel.objects.all().values()
    return render(request, 'productlist.html',{"productsdata":list(products)})

def del_by_id(request,id):
    product=productmodel.objects.get(pid=id)
    product.delete()
    return render(request, 'success1.html',{"messages":"product deleted successfully"})
def addtocart(request,id):
    product=productmodel.objects.get(pid=id)
    data=cart.objects.create(

        productid=product.pid,
        pprice=product.pprice
    )
    return render(request, 'success2.html',{"messages":"product added to cart successfully"})
def viewcart(request):
    carts=cart.objects.all().values()
    return render(request, 'viewcart.html',{"cartsdata":list(carts)})
def removefromcart(request,id):
    product=cart.objects.get(cartid=id)
    product.delete()
    return render(request, 'success3.html',{"messages":"product removed from cart successfully"})