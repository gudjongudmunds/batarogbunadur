from django.views.generic.base import TemplateView
from django.http import HttpResponseRedirect
from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.views.generic.edit import CreateView
from batar.models import Batar
from bunadur.models import Bunadur
from aflaheimildir.models import (
    Aflhlutdeild,
    Aflamark,
    Grasleyfi,
)
from .models import Fyrirspurn
from .forms import FyrirspurnForm

from itertools import chain

from django.http import JsonResponse
from .forms import VefUmsognForm
from spam_protection.mixins import SubmissionRateLimitMixin


def vista_umsogn(request):
    if request.method == "POST":
        form = VefUmsognForm(request.POST)

        if form.is_valid():
            form.save()
            return JsonResponse({"success": True})

    return JsonResponse({"success": False})


class FyrirspurnView(SubmissionRateLimitMixin, CreateView):
    model = Fyrirspurn
    form_class = FyrirspurnForm
    template_name = 'heim/fyrirspurn.html'
    success_url = 'fyrirspurn/takk'

    rate_limit_form_type = "general_contact"
    
class FyrirspurntakkView(TemplateView):
    template_name= 'heim/fyrirspurntakk.html'
    

class IndexView(TemplateView):
    template_name = 'heim/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Two boats, ordered by rodun
        context['batar_list'] = (
            Batar.objects
            .filter(birta=True)
            .order_by('-rodun')[:2]
        )

        # Two equipment listings, ordered by rodun
        context['bunadur_list'] = (
            Bunadur.objects
            .filter(birta=True)
            .order_by('-rodun')[:2]
        )

        # Two newest fishing quota listings
        aflaheim_list = sorted(
            chain(
                Aflhlutdeild.objects.filter(birta=True),
                Aflamark.objects.filter(birta=True),
                Grasleyfi.objects.filter(birta=True),
            ),
            key=lambda x: x.nyskr_dags,
            reverse=True
        )

        context['aflaheim_list'] = aflaheim_list[:2]

        return context