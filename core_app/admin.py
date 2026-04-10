from django.contrib import admin
from .models import Category,City,Ad,Favorite,Banner

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name','slug')

@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ('title','author','category','price','is_moderated','created_at','is_top')

@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user','ad')

@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ('title','is_active','link')
