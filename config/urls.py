"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from paginasdeinicio import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.v_paginainicio, name='pagina inicial'),
    path('registro/',views.v_paginaregistro, name='pagina registro'),
    path('tareas/', views.v_tareas, name='tareas'),
    path('tareascompletadas/', views.v_tareasCompletadas, name='tareas completadas'),
    path('cerrarsesion/', views.v_cerrarSesion, name='cerrar sesion'),
    path('iniciarsesion/', views.v_iniciarSesion, name='iniciar sesion'),
    path('tareas/creartarea/', views.v_crearTarea, name='crear tarea'),
    path('tareas/<int:tarea_id>/', views.v_detalleTarea, name='detalle tarea'),
    path('tareas/<int:tarea_id>/completado/', views.v_completarTarea, name='completar tarea'),
    path('tareas/<int:tarea_id>/eliminado/', views.v_eliminarTarea, name='eliminar tarea'),
]
