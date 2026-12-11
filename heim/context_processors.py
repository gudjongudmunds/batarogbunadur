from batar.models import Batar
from bunadur.models import Bunadur
from aflaheimildir.models import (
    Aflamark,
    Aflhlutdeild,
    Grasleyfi,
)
from .models import Announcement


def menu_items(request):
    """
    Stjórnar hvaða aðalvalmyndarliðir birtast.
    Sýnir aðeins flokka sem innihalda a.m.k.
    eina færslu með birta=True.
    """

    has_batar = Batar.objects.filter(
        birta=True
    ).exists()

    has_bunadur = Bunadur.objects.filter(
        birta=True
    ).exists()

    has_aflaheimildir = (
        Aflamark.objects.filter(birta=True).exists()
        or Aflhlutdeild.objects.filter(birta=True).exists()
        or Grasleyfi.objects.filter(birta=True).exists()
    )

    return {
        "has_batar": has_batar,
        "has_bunadur": has_bunadur,
        "has_aflaheimildir": has_aflaheimildir,
    }

def announcement(request):
    return {
        "announcement": Announcement.objects.filter(
            published=True
        ).order_by("-created").first()
    }