from django import forms


class MediaTestForm(forms.Form):
    image = forms.ImageField()