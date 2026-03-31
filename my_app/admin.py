from django.contrib import admin
from my_app.models import std
class std_admin(admin.ModelAdmin):
    list_display=['std_id','std_name']
admin.site.register(std,std_admin)
# Register your models here.
