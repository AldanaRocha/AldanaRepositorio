from .models import Prestamos
from django.views.generic import ListView,CreateView, UpdateView,DeleteView
from django.urls import reverse_lazy, reverse

class PrestamoLista(ListView):
    model = Prestamos
    template_name = 'prestamos.html'
    
class PrestamoNuevo(CreateView):
    model = Prestamos
    template_name='prestamos_crear.html'
    fields = ['libro','usuario','fecha_prestamo','fecha_devolucion','devuelto']
    
    def get_success_url(self):
        return reverse_lazy('Prestamos')
    
    
class PrestamoEditar(UpdateView):
    model = Prestamos
    template_name='prestamos_editar.html'
    fields = ['libro','usuario','fecha_prestamo','fecha_devolucion','devuelto']
    success_url = reverse_lazy('Prestamos')

class PrestamoEliminar(DeleteView):
    model = Prestamos
    success_url = reverse_lazy('Prestamos')