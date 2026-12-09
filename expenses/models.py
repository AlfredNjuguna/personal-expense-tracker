from django.db import models
from django.utils import timezone

class Expense(models.Model):
    description = models.CharField(max_length = 200 )
    amount = models.DecimalField(
        max_digits = 10,
          decimal_places = 2 )
    date_Time = models.DateTimeField(auto_now_add = True )
    expense_date = models.DateField(default=timezone.localdate)

    def __str__(self):
        return self.description