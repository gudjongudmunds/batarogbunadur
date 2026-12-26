from django import forms
from .models import BatarFyrirspurn, Batar
from PIL import Image, UnidentifiedImageError

def validate_boat_image(uploaded_file):
    if not uploaded_file:
        return uploaded_file

    # Maximum 5 MB per image
    max_size = 5 * 1024 * 1024

    if uploaded_file.size > max_size:
        raise forms.ValidationError(
            "Myndin má ekki vera stærri en 5 MB."
        )

    # Check the actual image format
    try:
        uploaded_file.seek(0)

        with Image.open(uploaded_file) as image:
            if image.format not in ("JPEG", "PNG", "WEBP"):
                raise forms.ValidationError(
                    "Aðeins JPG, PNG og WebP myndir eru leyfðar."
                )

            image.verify()

    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError):
        raise forms.ValidationError(
            "Skráin er ekki gild mynd."
        )

    finally:
        uploaded_file.seek(0)

    return uploaded_file

class BatarfyrirspurnForm(forms.ModelForm):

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
        model = BatarFyrirspurn
        fields = ['tengil_nafn', 
                  'tengil_tp', 
                  'tengil_simi', 
                  'fyrirspurn'
                  ]
        labels = {'tengil_nafn':'Tengiliður', 
                  'tengil_tp':'Tölvupóstur', 
                  'tengil_simi':'Sími', 
                  'fyrirspurn':'Skráðu fyrirspurn hér'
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


class BatarskraningForm(forms.ModelForm):

    website = forms.CharField(
        required=False,
        widget=forms.HiddenInput()
    )

    # Keep your existing code below


    class Meta:
        model = Batar
        fields = ['nr', 
                  'nafn', 
                  'lys_vel_selj', 
                  'lys_taeki_selj', 
                  'lys_fylgi_selj', 
                 'lys_annad_selj', 
                 'tengil_nafn', 
                 'tengil_tp', 
                 'tengil_simi', 
                 'mynd1', 
                 'mynd2', 
                 'mynd3', 
                 'mynd4', 
                 'mynd5', 
                 'mynd6',
                 'mynd7', 
                 'mynd8', 
                 'mynd9', 
                 'mynd10', 
                 'mynd11', 
                 'mynd12', 
                 'mynd13', 
                 'mynd14', 
                 'mynd15', 
                 'mynd16', 
                 'mynd17', 
                 'mynd18', 
                 'mynd19', 
                 'mynd20'
                 ]
        widgets = {
            'mynd1': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd2': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd3': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd4': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd5': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd6': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd7': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd8': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd9': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd10': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd11': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd12': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd13': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd14': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd15': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd16': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd17': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd18': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd19': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
            'mynd20': forms.ClearableFileInput(attrs={'class': 'image-upload'}),
        }
        labels = {
            'nr':'Nr. báts', 
            'nafn':'Nafn og umdæmisnúmer báts', 
            'lys_vel_selj':'Vélbúnaður',
            'lys_taeki_selj':'Tækjabúnaður (já/nei/gerð)',
            'lys_fylgi_selj':'Hvað fylgir bátnum?',
            'lys_annad_selj':'Annað',
            'tengil_nafn':'Nafn tengiliðs',
            'tengil_tp':'Tölvupóstur tengiliðs',
            'tengil_simi':'Sími tengiliðs',
            'mynd1':'Tengdu mynd nr. 1 (hægt að tengja allt að 20 myndir)',
            'mynd2':'Tengdu mynd nr. 2',
            'mynd3':'Tengdu mynd nr. 3',
            'mynd4':'Tengdu mynd nr. 4',
            'mynd5':'Tengdu mynd nr. 5',
            'mynd6':'Tengdu mynd nr. 6',
            'mynd7':'Tengdu mynd nr. 7',
            'mynd8':'Tengdu mynd nr. 8',
            'mynd9':'Tengdu mynd nr. 9',
            'mynd10':'Tengdu mynd nr. 10',
            'mynd11':'Tengdu mynd nr. 11',
            'mynd12':'Tengdu mynd nr. 12',
            'mynd13':'Tengdu mynd nr. 13',
            'mynd14':'Tengdu mynd nr. 14',
            'mynd15':'Tengdu mynd nr. 15',
            'mynd16':'Tengdu mynd nr. 16',
            'mynd17':'Tengdu mynd nr. 17',
            'mynd18':'Tengdu mynd nr. 18 (þrjár myndir í viðbót)',
            'mynd19':'Tengdu mynd nr. 19',
            'mynd20':'Tengdu mynd nr. 20 (síðast myndin)',
            }
        
    def clean(self):
        cleaned_data = super().clean()

        for number in range(1, 21):
            field_name = f"mynd{number}"
            uploaded_file = cleaned_data.get(field_name)

            if uploaded_file:
                try:
                    cleaned_data[field_name] = validate_boat_image(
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
