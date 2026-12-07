from django.urls import path
from django.views.generic import TemplateView


from .views import (
    AflaheimlistiView,
    AflaheimskraningView,
    AflhlutdeildLysingView,
    AflamarkLysingView,
    GrasleyfiLysingView,
    AflaheimFyrirspurnView,
    AflaheimSkraningTakkView,
)

urlpatterns = [

    path(
        'skraning/takk/',
        AflaheimSkraningTakkView.as_view(),
        name='aflaheimskraningtakk_sida'
    ),

    path(
        '',
        AflaheimlistiView.as_view(),
        name='aflaheimlisti_sida'
    ),

    path(
        'skraning/',
        AflaheimskraningView.as_view(),
        name='aflaheimskraning_sida'
    ),

    path(
        'aflhlutdeild/<slug:slug>/',
        AflhlutdeildLysingView.as_view(),
        name='aflhlutdeildlysing_sida'
    ),

    path(
        'aflamark/<slug:slug>/',
        AflamarkLysingView.as_view(),
        name='aflamarklysing_sida'
    ),

    path(
        'grasleyfi/<slug:slug>/',
        GrasleyfiLysingView.as_view(),
        name='grasleyfilysing_sida'
    ),

    path(
        'fyrirspurn/<str:tegund>/<slug:slug>/',
        AflaheimFyrirspurnView.as_view(),
        name='aflaheimfyrirspurn_sida'
    ),

    path(
        'fyrirspurn/takk/',
        TemplateView.as_view(
        template_name='aflaheimildir/aflaheimfyrirspurntakk.html'
        ),
        name='aflaheimfyrirspurntakk_sida'
    ),

]