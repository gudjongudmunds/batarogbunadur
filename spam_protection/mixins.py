from django.http import HttpResponse

from .rate_limit import check_submission_limit


class SubmissionRateLimitMixin:
    """
    Protects customer forms against excessive submissions.
    """

    rate_limit_form_type = None

    def post(self, request, *args, **kwargs):

        if not self.rate_limit_form_type:
            raise ValueError(
                "rate_limit_form_type is not configured"
            )

        if not check_submission_limit(
            request,
            self.rate_limit_form_type
        ):
            return HttpResponse(
                "Of margar innsendingar. "
                "Vinsamlegast reyndu aftur síðar.",
                status=429,
                content_type="text/plain; charset=utf-8"
            )

        return super().post(request, *args, **kwargs)