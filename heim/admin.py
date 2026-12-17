from django.contrib import admin

from .models import Fyrirspurn
from .models import PageVisit
# Register your models here.
from .models import VefUmsogn
from .models import Announcement
from .models import Hofn

@admin.register(Hofn)
class HofnAdmin(admin.ModelAdmin):
    list_display = (
        "nafn",
        "hofn_vikunnar",
    )


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "published",
        "created",
    )

    list_filter = (
        "published",
    )

admin.site.register(VefUmsogn)

class FyrirspurnAdmin(admin.ModelAdmin):
    list_display= ('dags','titill','nafn','svarad',)

@admin.register(PageVisit)
class PageVisitAdmin(admin.ModelAdmin):
    list_display = ('url', 'visit_count')
    search_fields = ('url',)


admin.site.register(Fyrirspurn, FyrirspurnAdmin)

