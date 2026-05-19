from django.urls import path
from . import views
from .views import ReceiptListView

urlpatterns = [
    # path('',views.home),
    path('receipts',ReceiptListView.as_view() , name='home'),
    # path('contact/',views.contact),
    path('about/',views.about),
    path('create/', views.create_receipt),
    path('edit/<int:id>', views.receipt_edit),
]