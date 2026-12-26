from itertools import chain

from django.views.generic import (
    DetailView,
    TemplateView,
    CreateView,
)
from django.urls import reverse_lazy
from django.shortcuts import redirect
from django.http import HttpResponse

from spam_protection.mixins import SubmissionRateLimitMixin
from spam_protection.rate_limit import check_submission_limit

from .models import (
    Aflhlutdeild,
    Aflamark,
    Grasleyfi,
    AflaheimFyrirspurn,
    Tegundsjavaraf,
)

from .forms import (
    AflhlutdeildForm,
    AflamarkForm,
    GrasleyfiForm,
    AflaheimFyrirspurnForm,
)


# ==========================================
# AF LAHEIMILDIR - REGISTRATION THANK YOU
# ==========================================

class AflaheimSkraningTakkView(TemplateView):

    template_name = "aflaheimildir/aflaheimskraningtakk.html"


# ==========================================
# DETAIL VIEWS
# ==========================================

class AflhlutdeildLysingView(DetailView):

    model = Aflhlutdeild
    template_name = "aflaheimildir/aflhlutdeildlysing.html"
    slug_field = "slug"
    slug_url_kwarg = "slug"


class AflamarkLysingView(DetailView):

    model = Aflamark
    template_name = "aflaheimildir/aflamarklysing.html"
    slug_field = "slug"
    slug_url_kwarg = "slug"


class GrasleyfiLysingView(DetailView):

    model = Grasleyfi
    template_name = "aflaheimildir/grasleyfilysing.html"
    slug_field = "slug"
    slug_url_kwarg = "slug"


# ==========================================
# AF LAHEIMILDIR REGISTRATION
# RATE LIMIT: 3 ATTEMPTS PER HOUR
# ==========================================

class AflaheimskraningView(
    SubmissionRateLimitMixin,
    TemplateView
):

    rate_limit_form_type = "quota_registration"

    template_name = "aflaheimildir/aflaheimskraning.html"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["aflhlutdeild_form"] = AflhlutdeildForm()
        context["aflamark_form"] = AflamarkForm()
        context["grasleyfi_form"] = GrasleyfiForm()

        context["message_aflah"] = (
            "ATH! Eftir að upplýsingar hafa verið skráðar "
            "fer skipasali yfir skráninguna og verður í "
            "sambandi við eiganda áður en aflaheimildir "
            "eru skráðar á söluskrá."
        )

        return context

    def post(self, request, *args, **kwargs):

        # Check rate limit before processing registration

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

        form_type = request.POST.get("form_type")

        # ----------------------------------
        # AFLAHLUTDEILD
        # ----------------------------------

        if form_type == "hlutdeild":

            form = AflhlutdeildForm(request.POST)

            if form.is_valid():

                form.save()

                return redirect(
                    "aflaheimskraningtakk_sida"
                )

        # ----------------------------------
        # AFLAMARK
        # ----------------------------------

        elif form_type == "aflamark":

            form = AflamarkForm(request.POST)

            if form.is_valid():

                form.save()

                return redirect(
                    "aflaheimskraningtakk_sida"
                )

        # ----------------------------------
        # GRÁSLEPPULEYFI
        # ----------------------------------

        elif form_type == "grasleyfi":

            form = GrasleyfiForm(request.POST)

            if form.is_valid():

                grasleyfi = form.save(commit=False)

                grasleyfi.tegsjavaraf = (
                    Tegundsjavaraf.objects.get(
                        tegundsjavaraf="Grásleppa"
                    )
                )

                grasleyfi.save()

                return redirect(
                    "aflaheimskraningtakk_sida"
                )

        return self.get(request, *args, **kwargs)


# ==========================================
# AF LAHEIMILDIR INQUIRY
# RATE LIMIT: 5 ATTEMPTS PER HOUR
# ==========================================

class AflaheimFyrirspurnView(
    SubmissionRateLimitMixin,
    CreateView
):

    rate_limit_form_type = "quota_inquiry"

    model = AflaheimFyrirspurn

    form_class = AflaheimFyrirspurnForm

    template_name = "aflaheimildir/aflaheimfyrirspurn.html"

    success_url = reverse_lazy(
        "aflaheimfyrirspurntakk_sida"
    )

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["tegund"] = self.kwargs.get("tegund")
        context["slug"] = self.kwargs.get("slug")

        return context

    def form_valid(self, form):

        form.instance.tegund = self.kwargs["tegund"]
        form.instance.slug = self.kwargs["slug"]

        return super().form_valid(form)


# ==========================================
# AF LAHEIMILDIR LIST
# ==========================================

class AflaheimlistiView(TemplateView):

    template_name = "aflaheimildir/aflaheimlisti.html"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        aflhlutdeildir = (
            Aflhlutdeild.objects
            .filter(birta=True)
        )

        aflamork = (
            Aflamark.objects
            .filter(birta=True)
        )

        grasleyfi = (
            Grasleyfi.objects
            .filter(birta=True)
        )

        all_items = list(
            chain(
                aflhlutdeildir,
                aflamork,
                grasleyfi
            )
        )

        tegund_filter = self.request.GET.get("tegund")

        if tegund_filter:

            all_items = [
                item
                for item in all_items
                if item.tegund == tegund_filter
            ]

        all_items.sort(
            key=lambda x: (
                x.rodun if x.rodun is not None else 9999,
                x.nyskr_dags
            )
        )

        context["aflaheimildir"] = all_items

        return context