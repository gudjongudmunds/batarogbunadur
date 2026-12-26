from django import forms
from PIL import Image, UnidentifiedImageError

from .models import BunadurFyrirspurn, Bunadur


# ==========================================
# IMAGE UPLOAD SECURITY
# ==========================================

def validate_equipment_image(uploaded_file):
    if not uploaded_file:
        return uploaded_file

    # Maximum image size: 5 MB
    max_size = 5 * 1024 * 1024

    if uploaded_file.size > max_size:
        raise forms.ValidationError(
            "Myndin má ekki vera stærri en 5 MB."
        )

    # Validate actual image format
    try:
        uploaded_file.seek(0)

        with Image.open(uploaded_file) as image:
            if image.format not in ("JPEG", "PNG", "WEBP"):
                raise forms.ValidationError(
                    "Aðeins JPG, PNG og WebP myndir eru leyfðar."
                )

            image.verify()

    except (
        UnidentifiedImageError,
        OSError,
        ValueError,
        Image.DecompressionBombError
    ):
        raise forms.ValidationError(
            "Skráin er ekki gild mynd."
        )

    finally:
        uploaded_file.seek(0)

    return uploaded_file


# ==========================================
# EQUIPMENT INQUIRY FORM
# ==========================================

class BunadurfyrirspurnForm(forms.ModelForm):

    website = forms.CharField(
        required=False,
        widget=forms.HiddenInput()
    )

    boat_name = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.HiddenInput()
    )

    class Meta:
        model = BunadurFyrirspurn

        fields = [
            'tengil_nafn',
            'tengil_tp',
            'tengil_simi',
            'fyrirspurn'
        ]

        labels = {
            'tengil_nafn': 'Tengiliður',
            'tengil_tp': 'Tölvupóstur',
            'tengil_simi': 'Sími',
            'fyrirspurn': 'Skráðu fyrirspurn hér'
        }

    def __init__(self, *args, **kwargs):
        boat = kwargs.pop('boat', None)
        super().__init__(*args, **kwargs)

        if boat:
            self.fields['boat_name'].initial = boat.nafn

    def clean_website(self):
        website = self.cleaned_data.get("website", "")

        if website:
            raise forms.ValidationError(
                "Ekki tókst að senda eyðublaðið."
            )

        return website


# ==========================================
# EQUIPMENT REGISTRATION FORM
# ==========================================

class BunadurskraningForm(forms.ModelForm):

    website = forms.CharField(
        required=False,
        widget=forms.HiddenInput()
    )

    class Meta:
        model = Bunadur

        fields = [
            'nafn',
            'lys_selj',
            'tengil_nafn',
            'tengil_tp',
            'tengil_simi',
            'mynd1',
            'mynd2',
            'mynd3',
            'mynd4',
            'mynd5',
            'mynd6'
        ]

        widgets = {
            f'mynd{i}': forms.ClearableFileInput(
                attrs={'class': 'image-upload'}
            )
            for i in range(1, 7)
        }

        labels = {
            'nafn': 'Nafn á búnaði',
            'lys_selj': 'Lýsing á búnaði',
            'tengil_nafn': 'Nafn tengiliðs',
            'tengil_tp': 'Tölvupóstur tengiliðs',
            'tengil_simi': 'Sími tengiliðs',
            'mynd1': 'Tengdu mynd nr. 1 (hægt að senda allt að sex myndir)',
            'mynd2': 'Tengdu mynd nr. 2',
            'mynd3': 'Tengdu mynd nr. 3',
            'mynd4': 'Tengdu mynd nr. 4',
            'mynd5': 'Tengdu mynd nr. 5',
            'mynd6': 'Tengdu mynd nr. 6 (síðasta myndin)'
        }

    def clean(self):
        cleaned_data = super().clean()

        for number in range(1, 7):
            field_name = f"mynd{number}"
            uploaded_file = cleaned_data.get(field_name)

            if uploaded_file:
                try:
                    cleaned_data[field_name] = validate_equipment_image(
                        uploaded_file
                    )
                except forms.ValidationError as error:
                    self.add_error(field_name, error)

        return cleaned_data

    def clean_website(self):
        website = self.cleaned_data.get("website", "")

        if website:
            raise forms.ValidationError(
                "Ekki tókst að senda eyðublaðið."
            )

        return website