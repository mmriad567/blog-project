from django.contrib import admin
from .models import Post,Comment

# Register your models here.
class PostAdmin(admin.ModelAdmin):
    list_display=('title','author','created_date','published_date')
    list_filter=('published_date',)
    search_fields=('title','content')


admin.site.register(Post,PostAdmin)