from django.urls import path
from . import views, menu
from django.contrib.auth.views import LogoutView
from django.shortcuts import redirect
from . import views

urlpatterns = [
    # raíz de la app autenticacion -> mostrar login (esto hace que http://127.0.0.1:8000/ muestre el login)
    path('', views.iniciar_sesion, name='login'),

    # rutas de autenticación
    path('registro/', views.registro_view, name='registro'),
    path('login/', views.iniciar_sesion, name='login'),  # redundante pero útil si quieres /login/
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('invitado/', views.login_como_invitado, name='invitado'),

    # ruta del menú principal dentro de la app
    path('menu/', menu.menu_principal, name='menu_principal'),
    path('inventario/', views.inventario, name='inventario'),
    path('inventario/agregar/', views.agregar_producto, name='agregar_producto'),
    path('inventario/editar/<int:producto_id>/', views.editar_producto, name='editar_producto'),
    path('inventario/eliminar/<int:producto_id>/', views.eliminar_producto, name='eliminar_producto'),
    
]
