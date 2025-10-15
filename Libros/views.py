from .models import Libro
from django.views.generic import ListView,CreateView, UpdateView,DeleteView
from django.urls import reverse_lazy
from django.shortcuts import render




class libroListView(ListView):
    model = Libro  
    template_name = 'libros.html'

    def listalibros(request):
     libros = Libro.objects.all()  
     return render(request, 'libros.html', {'libros': libros})
    



class libroNuevo(CreateView):
    model = Libro
    template_name='libros_crear.html'
    fields = ['titulo','autor','año','disponible','categoria','portada','stock']
    
    def get_success_url(self):
        return reverse_lazy('Libros')
    
class libroEditar(UpdateView):
    model = Libro
    template_name='libros_editar.html'
    fields = ['titulo','autor','año','disponible','categoria','portada','stock']
    success_url = reverse_lazy('Libros')

class libroEliminar(DeleteView):
    model = Libro
    success_url = reverse_lazy('Libros')

 
