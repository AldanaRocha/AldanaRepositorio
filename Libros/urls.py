from django.urls import path
from .views import libroListView, libroNuevo, libroEditar, libroEliminar

urlpatterns=[
 
 path('', libroListView.as_view(), name='Libros'),

 path('nuevo/', libroNuevo.as_view(), name='libronuevo'),

 path('<int:pk>/libroeditar/', libroEditar.as_view(), name='libroeditar'),
 path('<int:pk>/libroeliminar/', libroEliminar.as_view(), name= 'libroeliminar'),
 
]
