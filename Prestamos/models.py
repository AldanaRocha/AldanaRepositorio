from django.db import models
from Libros.models import Libro
from django.core.exceptions import ValidationError
from django.conf import settings

class Prestamos(models.Model):
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE, related_name='prestamo')
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE, related_name='prestamos')
    fecha_prestamo = models.DateField()
    fecha_devolucion= models.DateField ( null=True, blank=True)
    devuelto = models.BooleanField (default=False)

    class Meta:
        verbose_name = "Préstamo"
        verbose_name_plural = "Préstamos"
    
    def __str__(self):
        return f"{self.libro.titulo} - usuario: {self.usuario} - ({self.fecha_prestamo})"
    
    def clean(self):
        if not self.pk and not self.libro.tiene_stock():
            raise ValidationError(
                f"{self.libro.titulo}'. No hay ejemplares disponibles."
            )
    
    def save(self, *args, **kwargs):
        es_nuevo = self.pk is None
        
        if es_nuevo:
            self.clean()
            self.libro.reducir_stock()
        
        super().save(*args, **kwargs)
    
    def marcar_devuelto(self):
        from django.utils import timezone
        
        if not self.devuelto:
            self.devuelto = True
            self.fecha_devolucion = timezone.now().date()
            self.save(update_fields=['devuelto', 'fecha_devolucion'])
            self.libro.aumentar_stock()