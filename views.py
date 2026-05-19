from django.shortcuts import render, redirect,get_object_or_404
from django.http import HttpResponse
from .models import Receipt
from django.views.generic import ListView
from .forms import ReceiptForm
# Create your views here.

def home(request):
   receipts= Receipt.objects.all()
   context = {'receipts': receipts}
   print(context['receipts'])
   return render(request,'Tenancy_app/home.html', context)
   # return HttpResponse('<h1>hello django<h1>')

def create_receipt(request):
   if request.method == 'GET':
      context = {'form' : ReceiptForm()}
      return render(request , 'Tenancy_app/receipt_form.html', context)
   # return HttpResponse('<h1>This is contact page</h1>')

   elif request.method == 'POST':
      form = ReceiptForm(request.POST)
      if form.is_valid():
         form.save()
         return redirect('home')
      else:
         return render(request, 'Tenancy_app/receipt_form.html', {'form': form})

def about(request):
   return HttpResponse('<h1>this is an about page</h1>')


class ReceiptListView(ListView):
   model = Receipt
   template_name = 'Tenancy_app/home.html'
   context_object_name = 'receipts'

def receipt_edit(request,id):
   receipts = get_object_or_404(Receipt, id= id)

   if request.method == 'GET':
      context = {'form': ReceiptForm(instance= (receipts)), 'id': id}
      return render(request, 'Tenancy_app/receipt_edit.html', context)
   
   elif request.method == 'POST':
      form = ReceiptForm(request.POST, instance= receipts)
      if form.is_valid():
         form.save()
         return redirect('home')
      else:
         return render(request, 'Tenancy_app/receipt_edit.html', context)