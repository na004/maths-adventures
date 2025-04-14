from django.contrib import admin
from django.utils.html import mark_safe
from .models import AvatarAnimal, AvatarBackground, StudentCurrentAvatar, StudentAnimal, StudentBackground
from .forms import AvatarAnimalForm, AvatarBackgroundForm

admin.site.register(AvatarAnimal)
admin.site.register(AvatarBackground)
admin.site.register(StudentCurrentAvatar)
admin.site.register(StudentAnimal)
admin.site.register(StudentBackground)
