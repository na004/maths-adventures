from django import forms
from django_svg_image_form_field import SvgAndImageFormField

from .models import AvatarAnimal, AvatarBackground, StudentCurrentAvatar, StudentAnimal, StudentBackground


class AvatarAnimalForm(forms.ModelForm):
    animal_image = SvgAndImageFormField()  # ⬅️ this must match the model field

    class Meta:
        model = AvatarAnimal
        fields = ['animal_name', 'animal_image']

class AvatarBackgroundForm(forms.ModelForm):
    background_image = SvgAndImageFormField()  # ⬅️ match the field exactly

    class Meta:
        model = AvatarBackground
        fields = ['background_name', 'background_image']
