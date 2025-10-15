from django.views.generic import CreateView, ListView , DeleteView , UpdateView
from .models import Categoria
from django.urls import reverse_lazy


class categoriaListView(ListView):
    model = Categoria
    template_name = 'categorias.html'

    
class categoriaDeleteView(DeleteView):
    model = Categoria
    success_url = reverse_lazy('categorias')

class categoriaCreateView(CreateView):
    model = Categoria
    template_name = 'categorias_crear.html'
    fields= ['nombre', 'descripcion','fecha_creacion']

    def get_success_url(self):
        return reverse_lazy('categorias')

class categoriaUpdateView(UpdateView):
    model = Categoria
    template_name = 'categorias_editar.html'
    fields = ['nombre', 'descripcion','fecha_creacion']
    success_url= reverse_lazy('categorias')

