from django.forms import ModelForm

from .models import Receipt


class ReceiptForm(ModelForm):
    class Meta:
        model = Receipt
        fields = ['student_name','description','amount']
