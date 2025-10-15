from django.urls import path
from .views import PrestamoLista, PrestamoNuevo, PrestamoEditar, PrestamoEliminar

urlpatterns=[
 
 path('', PrestamoLista.as_view(), name='Prestamos'),

 path('nuevo/', PrestamoNuevo.as_view(), name='Prestamonuevo'),

 path('<int:pk>/libroeditar/', PrestamoEditar.as_view(), name='Prestamoeditar'),
 path('<int:pk>/libroeliminar/', PrestamoEliminar.as_view(), name= 'Prestamoeliminar'),
 
]
