 
# ipo/models.py

from django.db import models

class IPO(models.Model):
    company_name = models.CharField(max_length=100)
    issue_price = models.DecimalField(max_digits=10, decimal_places=2)
    open_date = models.DateField()
    close_date = models.DateField()
