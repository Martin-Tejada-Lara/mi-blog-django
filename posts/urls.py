from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('post/<int:id>/', views.detalle, name='detalle'),
    path('crear/', views.crear_post, name='crear_post'),
    path('registro/', views.registro, name='registro'),
    path('post/<int:id>/editar/', views.editar_post, name='editar_post'),
    path('post/<int:id>/eliminar/', views.eliminar_post, name='eliminar_post'),
    path('perfil/', views.perfil, name='perfil'),
]