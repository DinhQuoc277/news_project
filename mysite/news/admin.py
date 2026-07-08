from django.contrib import admin
from .models import Category
from .models import Article,Feed
from .define import *


# Register your models here.

class CategoryAmin(admin.ModelAdmin):
    list_display = ('name','status','is_homepage','layout','ordering')
    # prepopulated_fields = {'slug': ('name',)}
    list_filter = ["is_homepage","status","layout"]
    search_fields = ["name"]

    class Media:
        js = ADMIN_SRC_JS
        css = ADMIN_SRC_CSS

class ArticleAmin(admin.ModelAdmin):
    list_display = ('name','status','category','ordering','special')
    # prepopulated_fields = {'slug': ('name',)}
    list_filter = ["status","special",'category']
    search_fields = ["name"]

    class Media:
        js = ADMIN_SRC_JS
        css = ADMIN_SRC_CSS

class FeedAmin(admin.ModelAdmin):
    list_display = ('name','status','ordering')
    # prepopulated_fields = {'slug': ('name',)}
    list_filter = ["status"]
    search_fields = ["name"]

    class Media:
        js = ADMIN_SRC_JS

admin.site.register(Article,ArticleAmin)
admin.site.register(Category,CategoryAmin)
admin.site.register(Feed,FeedAmin)

admin.site.site_header = ADMIN_HEADER_NAME