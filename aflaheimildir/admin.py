from django.contrib import admin

from .models import (
    Tegundsjavaraf,
    Aflhlutdeild,
    Aflamark,
    Grasleyfi,
    AflaheimFyrirspurn,
)


@admin.register(Aflhlutdeild)
class AflhlutdeildAdmin(admin.ModelAdmin):

    list_display = (
        'teg_hlutd',
        'tegsjavaraf',
        'tengil_nafn',
        'tengil_simi',
        'birta',
    )

    list_filter = (
        'birta',
        'teg_hlutd',
        'tegsjavaraf',
    )


@admin.register(Aflamark)
class AflamarkAdmin(admin.ModelAdmin):

    list_display = (
        'teg_amark',
        'tegsjavaraf',
        'magn_aflmark',
        'tengil_nafn',
        'tengil_simi',
        'birta',
    )

    list_filter = (
        'birta',
        'tegsjavaraf',
    )


@admin.register(Grasleyfi)
class GrasleyfiAdmin(admin.ModelAdmin):

    list_display = (
        'tegsjavaraf',
        'grslnr',
        'aaetl_samt_verd',
        'birta',
    )

    list_filter = (
        'birta',
        'tegsjavaraf',
    )


@admin.register(AflaheimFyrirspurn)
class AflaheimFyrirspurnAdmin(admin.ModelAdmin):

    list_display = (
        "slug",
        "skrdags",
        "tengil_nafn",
        "tengil_tp",
        "tengil_simi",
        "svarad",
    )

admin.site.register(Tegundsjavaraf)