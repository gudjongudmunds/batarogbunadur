from django import forms
from .models import Fyrirspurn
from .models import VefUmsogn


class VefUmsognForm(forms.ModelForm):
    class Meta:
        model = VefUmsogn
        fields = ["einkunn", "athugasemd"]

class FyrirspurnForm(forms.ModelForm):
    class Meta:
        model = Fyrirspurn
        fields = ['nafn', 'tp', 'titill', 'fyrirspurn']
        labels = {'nafn':'Nafn', 'tp':'Tölvupóstur', 'titill':'Titill', 'fyrirspurn':'Fyrirspurn'}
