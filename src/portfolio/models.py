from django.db import models


class Portfolio(models.Model):
    REBALANCE_CHOICES = [
        ('none', 'None (Buy & Hold)'),
        ('monthly', 'Monthly'),
        ('quarterly', 'Quarterly'),
        ('annually', 'Annually'),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    rebalance_frequency = models.CharField(
        max_length=20,
        choices=REBALANCE_CHOICES,
        default='quarterly',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class PortfolioHolding(models.Model):
    portfolio = models.ForeignKey(
        Portfolio,
        on_delete=models.CASCADE,
        related_name='holdings',
    )
    ticker = models.CharField(max_length=20, help_text="e.g. SPY, QQQ, TQQQ, TMF")
    weight = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        help_text="Target weight in % (e.g. 60.00)",
    )

    class Meta:
        unique_together = ('portfolio', 'ticker')

    def save(self, *args, **kwargs):
        self.ticker = self.ticker.upper().strip()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.ticker} ({self.weight}%)"