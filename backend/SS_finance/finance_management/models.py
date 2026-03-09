from django.db import models
from django.utils import timezone

class BaseExchangeRate(models.Model):
    base_currency = models.CharField(max_length=10, default='USD', unique=True)
    rates = models.JSONField(default=dict)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Exchange rates for {self.base_currency} (updated: {self.last_updated})"