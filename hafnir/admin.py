from django.contrib import admin
from .models import Hofn


@admin.register(Hofn)
class HofnAdmin(admin.ModelAdmin):

    list_display = (
        "rod",
        "nafn",
    )

    list_display_links = (
        "nafn",
    )

    list_editable = (
        "rod",
    )

    ordering = (
        "rod",
    )

    search_fields = (
        "nafn",
        "lysing",
    )