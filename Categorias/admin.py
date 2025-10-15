from django.contrib import admin
from .models import Categoria


@admin.register(Categoria)

class categoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'descripcion','fecha_creacion']