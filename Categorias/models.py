from django.db import models
from django.utils import timezone
class Categoria(models.Model):
    nombre = models.CharField(unique=True )        
    descripcion=models.TextField(blank=True, null=True)
    fecha_creacion= models.DateField(default=timezone.now)

    def __str__(self):
        return self.nombre

