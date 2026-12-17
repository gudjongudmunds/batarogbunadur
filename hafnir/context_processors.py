from datetime import date
from .models import Hofn


def hofn_vikunnar(request):

    hofnir = list(
        Hofn.objects.all().order_by("rod")
    )

    if not hofnir:
        return {
            "hofn_vikunnar": None
        }

    # Monday-based calendar week
    today = date.today()

    # Fixed reference Monday
    start_date = date(2026, 12, 14)

    weeks_passed = (
        today - start_date
    ).days // 7

    index = weeks_passed % len(hofnir)

    return {
        "hofn_vikunnar": hofnir[index]
    }