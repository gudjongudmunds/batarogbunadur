from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import OrdSkyring

@admin.register(OrdSkyring)
class OrdSkyringAdmin(admin.ModelAdmin):
    list_display = ("ord",)
    search_fields = ("ord", "skyring")