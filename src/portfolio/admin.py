from django.contrib import admin
from .models import Portfolio, PortfolioHolding


class PortfolioHoldingInline(admin.TabularInline):
    model = PortfolioHolding
    extra = 3


@admin.register(Portfolio)
class PortfolioAdmin(admin.ModelAdmin):
    list_display = ('name', 'rebalance_frequency', 'created_at')
    inlines = [PortfolioHoldingInline]