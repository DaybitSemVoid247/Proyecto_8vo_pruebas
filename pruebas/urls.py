from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Ruta del Login
    path('', TemplateView.as_view(template_name='login.html'), name='login'),
    
    # Ruta del Dashboard principal
    path('dashboard/', TemplateView.as_view(template_name='dashboard.html'), name='dashboard'),
    
    # NUEVAS RUTAS PARA LOS INCIDENTES (Asegúrate de que estas existan)
    path('dashboard/criticos/', TemplateView.as_view(template_name='incidentes/criticos.html'), name='criticos'),
    path('dashboard/progreso/', TemplateView.as_view(template_name='incidentes/enprogreso.html'), name='enprogreso'),
    path('dashboard/pendientes/', TemplateView.as_view(template_name='incidentes/pendientes.html'), name='pendientes'),
    path('dashboard/resueltos/', TemplateView.as_view(template_name='incidentes/resueltos.html'), name='resueltos'),
    path('dashboard/usuarios/', TemplateView.as_view(template_name='usuarios/usuarios.html'), name='usuarios'),
]
