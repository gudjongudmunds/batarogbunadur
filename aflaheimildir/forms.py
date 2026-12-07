from django import forms
from .models import (
    Aflhlutdeild,
    Aflamark,
    Grasleyfi,
    Tegundsjavaraf,
)

from .models import AflaheimFyrirspurn


class AflaheimFyrirspurnForm(forms.ModelForm):

    class Meta:
        model = AflaheimFyrirspurn

        fields = [
            'tengil_nafn',
            'tengil_tp',
            'tengil_simi',
            'fyrirspurn',
        ]

        labels = {
            'tengil_nafn': 'Tengiliður',
            'tengil_tp': 'Tölvupóstur',
            'tengil_simi': 'Sími',
            'fyrirspurn': 'Skráðu fyrirspurn hér',
        }
        

class AflhlutdeildForm(forms.ModelForm):

    class Meta:
        model = Aflhlutdeild

        fields = [
            'lys_selj',
            'tengil_nafn',
            'tengil_tp',
            'tengil_simi',
        ]

        labels = {
            'lys_selj': 'Lýsing',
            'tengil_nafn': 'Nafn',
            'tengil_tp': 'Tölvupóstur',
            'tengil_simi': 'Sími',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['lys_selj'].initial = (
            'Í aflamarki eða krókaaflamarki: \n'
            'Fisktegund: \n'
            'Tengt skipi nr.: \n'
            'Hlutdeild (%): \n'
            'Síðast úthlutað (kg): \n'
            'Verðhugmynd: \n'
            'Annað: '
        )


class AflamarkForm(forms.ModelForm):

    class Meta:
        model = Aflamark

        fields = [
            'lys_selj',
            'tengil_nafn',
            'tengil_tp',
            'tengil_simi',
        ]

        labels = {
            'lys_selj': 'Lýsing',
            'tengil_nafn': 'Nafn',
            'tengil_tp': 'Tölvupóstur',
            'tengil_simi': 'Sími',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['lys_selj'].initial = (
            'Í aflamarki eða krókaaflamarki: \n'
            'Fisktegund: \n'
            'Tengt skipi nr.: \n'
            'Magn (kg): \n'
            'Verðhugmynd: \n'
            'Annað: '
        )

class GrasleyfiForm(forms.ModelForm):

    class Meta:
        model = Grasleyfi

        fields = [
            'lys_selj',
            'tengil_nafn',
            'tengil_tp',
            'tengil_simi',
        ]

        labels = {
            'lys_selj': 'Lýsing',
            'tengil_nafn': 'Nafn',
            'tengil_tp': 'Tölvupóstur',
            'tengil_simi': 'Sími',
        }


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['lys_selj'].initial = (
            'Stærð leyfis (brt.): \n'
            'Númer leyfis (ef vitað): \n'
            'Tengt við skip nr.: \n'
            'Verðhugmynd: \n'
            'Aðrar upplýsingar: '
        )

        pass