from django.db import models

# Simple model to store trading data (optional)
class TradingData(models.Model):
    date = models.DateTimeField(auto_now_add=True)
    amount_traded = models.FloatField(default=0)
    total_trades = models.IntegerField(default=0)
    net_pnl = models.FloatField(default=0)
    buy_actions = models.IntegerField(default=0)
    sell_actions = models.IntegerField(default=0)
    hold_actions = models.IntegerField(default=0)
    
    def __str__(self):
        return f"Trading Data - {self.date.strftime('%Y-%m-%d')}"
