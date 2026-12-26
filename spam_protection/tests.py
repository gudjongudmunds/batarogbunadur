from datetime import timedelta
from unittest.mock import patch

from django.test import TestCase, RequestFactory
from django.utils import timezone

from .rate_limit import check_submission_limit


class SubmissionRateLimitTests(TestCase):

    def setUp(self):
        self.factory = RequestFactory()

        self.request = self.factory.post("/test/")
        self.request.META["REMOTE_ADDR"] = "192.0.2.251"

        self.now = timezone.now().replace(
            minute=15,
            second=0,
            microsecond=0
        )

    def test_boat_registration_limit(self):

        with patch(
            "spam_protection.rate_limit.timezone.now",
            return_value=self.now
        ):

            results = [
                check_submission_limit(
                    self.request,
                    "boat_registration"
                )
                for _ in range(5)
            ]

        self.assertEqual(
            results,
            [True, True, True, False, False]
        )

    def test_new_hour_resets_limit(self):

        with patch(
            "spam_protection.rate_limit.timezone.now"
        ) as mock_now:

            mock_now.return_value = self.now

            for _ in range(3):
                check_submission_limit(
                    self.request,
                    "boat_registration"
                )

            self.assertFalse(
                check_submission_limit(
                    self.request,
                    "boat_registration"
                )
            )

            mock_now.return_value = (
                self.now + timedelta(hours=1)
            )

            self.assertTrue(
                check_submission_limit(
                    self.request,
                    "boat_registration"
                )
            )

    def test_unknown_form_type(self):

        with self.assertRaises(ValueError):

            check_submission_limit(
                self.request,
                "unknown_form"
            )

    def test_boat_registration_returns_429(self):

        from batar.views import BataskraningView

        with patch(
            "spam_protection.mixins.check_submission_limit",
            return_value=False
        ):

            response = BataskraningView.as_view()(
                self.request
            )

        self.assertEqual(
            response.status_code,
            429
        )

        self.assertIn(
            "Of margar innsendingar",
            response.content.decode("utf-8")
        )

    def test_all_protected_views_return_429(self):

        from batar.views import (
            BaturfyrirspurnView,
            BataskraningView,
        )

        from bunadur.views import (
            BunadurfyrirspurnView,
            BunadurskraningView,
        )

        from aflaheimildir.views import (
            AflaheimFyrirspurnView,
            AflaheimskraningView,
        )

        protected_views = [
            BaturfyrirspurnView,
            BataskraningView,
            BunadurfyrirspurnView,
            BunadurskraningView,
            AflaheimFyrirspurnView,
            AflaheimskraningView,
        ]

        for view_class in protected_views:

            with self.subTest(view=view_class.__name__):

                with patch(
                    "spam_protection.mixins.check_submission_limit",
                    return_value=False
                ), patch(
                    "aflaheimildir.views.check_submission_limit",
                    return_value=False
                ):

                    response = view_class.as_view()(
                        self.request
                    )

                self.assertEqual(
                    response.status_code,
                    429
                )