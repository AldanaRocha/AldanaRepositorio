from django.urls import path
from .views import categoriaListView, categoriaCreateView, categoriaUpdateView, categoriaDeleteView
urlpatterns=[
    path('', categoriaListView.as_view(), name='categorias'),
    path ('crear/', categoriaCreateView.as_view(), name= 'crear'),
    path('<int:pk>/editar/', categoriaUpdateView.as_view(), name='editar'),
    path('<int:pk>/eliminar/', categoriaDeleteView.as_view(), name='eliminar'),
]