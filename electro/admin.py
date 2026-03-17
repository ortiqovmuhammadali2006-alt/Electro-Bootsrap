from django.contrib import admin
from .models import Category, Product, ProductImage

from django.utils.safestring import mark_safe

admin.site.site_header = 'Electro | Adminstrator'
admin.site.site_title = 'Electro'
admin.site.index_title = 'Admistration'


class ProductImageInline(admin.StackedInline):
    model = ProductImage
    extra = 1
    
    
    
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'qauntity', 'available', 'category', 'get_image')
    list_editable = ('category', )
    list_filter = ('category', )
    list_display_links = ('name',)
    search_fields = ('name', 'description', 'category__name')
    inlines = [ProductImageInline]
    
    prepopulated_fields = {'slug': ('name',)}
    
    @admin.display(description='Picture')
    def get_image(self, obj):
        return mark_safe(f'<img src="{obj.get_image()}" width="150px" >')
    
    
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon',)
    list_display_links = ('name',)
    search_fields = ('name',)
    
    prepopulated_fields = {'slug': ('name',)}


admin.site.register([ ProductImage])