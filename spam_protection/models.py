from django.db import models


class SubmissionRateLimit(models.Model):
    """
    Tracks customer form submissions
    for spam protection.
    """

    visitor_key = models.CharField(
        max_length=64,
        db_index=True
    )

    form_type = models.CharField(
        max_length=50
    )

    window_start = models.DateTimeField()

    attempt_count = models.PositiveIntegerField(
        default=0
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=[
                    "visitor_key",
                    "form_type",
                    "window_start"
                ],
                name="unique_submission_rate_window"
            )
        ]

    def __str__(self):
        return (
            f"{self.form_type}: "
            f"{self.attempt_count} attempts"
        )