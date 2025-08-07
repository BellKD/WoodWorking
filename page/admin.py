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
    inlines = [CategoryImageInline]
    list_display = ('title',)
    exclude = ('slug',)


@admin.register(Performance)
class PerformanceAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title',)


@admin.register(CategoryImage)
class CategoryImageAdmin(admin.ModelAdmin):
    list_display = ('category', 'image')
