from django.contrib import admin
from .models import Category, Performance, CategoryImage


class CategoryImageInline(admin.TabularInline):
    model = CategoryImage
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title',)
    inlines = [CategoryImageInline]


@admin.register(Performance)
class PerformanceAdmin(admin.ModelAdmin):
    list_display = ('title',)


@admin.register(CategoryImage)
class CategoryImageAdmin(admin.ModelAdmin):
    list_display = ('category', 'image')
