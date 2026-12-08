from datetime import date
from .models import OrdSkyring


def ord_dagsins(request):
    words = OrdSkyring.objects.all().order_by("id")

    if not words.exists():
        return {}

    index = date.today().toordinal() % words.count()

    return {
        "ord_dagsins": words[index]
    }