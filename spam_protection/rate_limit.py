import hashlib
import hmac
import ipaddress
from datetime import timedelta

from django.conf import settings
from django.db import transaction
from django.db.models import F
from django.utils import timezone

from .models import SubmissionRateLimit


FORM_LIMITS = {
    "boat_inquiry": 5,
    "boat_registration": 3,
    "equipment_inquiry": 5,
    "equipment_registration": 3,
    "quota_inquiry": 5,
    "quota_registration": 3,
    "general_contact": 5,
}

WINDOW_SECONDS = 3600


def get_visitor_key(request):
    """
    Create a private identifier from the visitor IP.

    Use REMOTE_ADDR rather than trusting
    user-supplied forwarding headers.
    """

    ip_address = request.META.get(
        "REMOTE_ADDR",
        ""
    )

    try:
        ip_address = str(
            ipaddress.ip_address(ip_address)
        )
    except ValueError:
        return None

    return hmac.new(
        settings.SECRET_KEY.encode(),
        ip_address.encode(),
        hashlib.sha256
    ).hexdigest()


def check_submission_limit(request, form_type):
    """
    Returns True when the submission is allowed.
    Returns False when the limit is exceeded.
    """

    if request.method != "POST":
        return True

    if form_type not in FORM_LIMITS:
        raise ValueError("Unknown form type")

    visitor_key = get_visitor_key(request)

    if visitor_key is None:
        return False

    now = timezone.now()

    # Fixed one-hour windows
    window_start = now.replace(
        minute=0,
        second=0,
        microsecond=0
    )

    limit = FORM_LIMITS[form_type]

    with transaction.atomic():

        record, created = (
            SubmissionRateLimit.objects.get_or_create(
                visitor_key=visitor_key,
                form_type=form_type,
                window_start=window_start,
                defaults={"attempt_count": 0}
            )
        )

        updated = (
            SubmissionRateLimit.objects.filter(
                pk=record.pk,
                attempt_count__lt=limit
            ).update(
                attempt_count=F("attempt_count") + 1
            )
        )

    return updated == 1