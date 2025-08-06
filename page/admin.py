from django.contrib import admin
from .models import Category, Performance, CategoryImage, Instructor


@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ('name',)


class CategoryImageInline(admin.TabularInline):
    model = CategoryImage
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title',)
    fields = ('title', 'slug', 'image', 'short_description', 'full_description')
    inlines = [CategoryImageInline]


@admin.register(Performance)
class PerformanceAdmin(admin.ModelAdmin):
    list_display = ('title',)


@admin.register(CategoryImage)
class CategoryImageAdmin(admin.ModelAdmin):
    list_display = ('category', 'image')
