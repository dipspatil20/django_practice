from django.shortcuts import render

# Create your views here.
def fashion(request):
    return render(request, 'fashion.html')

def electronics(request):
    return render(request, 'electronics.html')

def groceries(request):
    return render(request, 'groceries.html')
