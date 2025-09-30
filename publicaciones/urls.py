from django.urls import path, include
from .views import (
    ProductListView,
    ProductDetailView,
    ProductCreateView,
    ProductUpdateView,
    ProductDeleteView,
    VistaPrivada
)
from django.contrib.auth.decorators import login_required

urlpatterns = [
    # Página de inicio con listado de productos
    path('', ProductListView.as_view(), name='home'),

    # Página de detalle de cada producto
    path('producto/<int:pk>/', ProductDetailView.as_view(), name='detalle'),

    # Página para crear nueva publicación (solo usuarios autenticados)
    path('crear/', ProductCreateView.as_view(), name='crear'),

    # Página para editar publicación (solo autor autenticado)
    path('editar/<int:pk>/', ProductUpdateView.as_view(), name='editar'),

    # Página para eliminar publicación (solo autor autenticado)
    path('eliminar/<int:pk>/', ProductDeleteView.as_view(), name='eliminar'),

    # Vista privada protegida por login
    path('privado/', VistaPrivada.as_view(), name='vista_privada'),

    # Rutas de autenticación (login, logout, registro)
    path('usuarios/', include('usuarios.urls')),
]