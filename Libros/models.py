from django.db import models
from Categorias.models import Categoria
from django.urls import reverse

class Libro(models.Model):
    titulo = models.CharField()
    autor = models.CharField()
    año= models.IntegerField()
    disponible = models.BooleanField()
    categoria= models.ForeignKey(Categoria,on_delete=models.CASCADE, related_name='Libros')
    portada=models.ImageField(upload_to='Libros/', blank=True, null=True)
    stock=models.PositiveBigIntegerField(default=1)

    class Meta:
        verbose_name = 'Libro'
        verbose_name_plural = 'Libros'
        ordering=['-id']


    def __str__(self):
        return f"{self.titulo}- Autor: {self.autor}"
    
    def get_absolute_url(self):
        return reverse('Libros', kwargs={'pk': self.pk})    
    
    def tiene_stock(self):
        return self.stock > 0
    
    def reducir_stock(self):
        from django.core.exceptions import ValidationError
        if self.stock > 0:
            self.stock -= 1
            self.save()
        else:
            raise ValidationError("No hay stock disponible para este libro")
    
    def aumentar_stock(self):
        self.stock += 1
        self.save()
