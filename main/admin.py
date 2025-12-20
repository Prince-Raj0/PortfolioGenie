from django.contrib import admin
from .models import Category, PortfolioTemplate, UserPortfolio

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(PortfolioTemplate)
class PortfolioTemplateAdmin(admin.ModelAdmin):
    list_display = ('name', 'category')
    # This filter allows you to sort templates by category in the dashboard
    list_filter = ('category',)

@admin.register(UserPortfolio)
class UserPortfolioAdmin(admin.ModelAdmin):
    list_display = ('user', 'template', 'unique_identifier')