from django.db import models
from random import random

# Create your models here.
class Receipt(models.Model):
    Receipt_num = models.UUIDField(round(random()* 10000),unique= True).auto_created
    student_name = models.CharField(max_length=20, null= False, blank= False)
    description =models.TextField(max_length=300,null=False,blank= False)
    date_issued = models.DateField(auto_now_add= True)
    amount = models.DecimalField(decimal_places= 2, blank=False, null=False,max_digits= 10)
 
    def __str__(self):
        return self.student_name

    class Meta:
        ordering= ('-student_name',)
        db_table = 'receipt_tbl'
        