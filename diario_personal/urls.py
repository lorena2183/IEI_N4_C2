from django.urls import path, include
from rest_framework import routers
from diario_personal import views

enrutador = routers.DefaultRouter()

enrutador.register(r'Usuario', views.UsuarioViewSet)
enrutador.register(r'Categoria', views.CategoriaViewSet)
enrutador.register(r'Etiqueta', views.EtiquetaViewSet)
enrutador.register(r'EntradaDiario', views.EntradaDiarioViewSet)
enrutador.register(r'HistorialEntrada', views.HistorialEntradaViewSet)


urlpatterns = [
    path('usuarios/', views.UsuarioListView.as_view(), name='usuario_lista'),
    path('usuarios/nuevo/', views.UsuarioCreateView.as_view(), name='usuario_crear'),
    path('usuarios/<int:pk>/', views.UsuarioDetailView.as_view(), name='usuario_detalle'),
    path('usuarios/<int:pk>/editar/', views.UsuarioUpdateView.as_view(), name='usuario_editar'),
    path('usuarios/<int:pk>/eliminar/', views.UsuarioDeleteView.as_view(), name='usuario_eliminar'),



    path('categorias/', views.CategoriaListView.as_view(), name='categoria_lista'),
    path('categorias/nueva/', views.CategoriaCreateView.as_view(), name='categoria_crear'),
    path('categorias/<int:pk>/', views.CategoriaDetailView.as_view(), name='categoria_detalle'),
    path('categorias/<int:pk>/editar/', views.CategoriaUpdateView.as_view(), name='categoria_editar'),
    path('categorias/<int:pk>/eliminar/', views.CategoriaDeleteView.as_view(), name='categoria_eliminar'),

   
   
    path('etiquetas/', views.EtiquetaListView.as_view(), name='etiqueta_lista'),
    path('etiquetas/nueva/', views.EtiquetaCreateView.as_view(), name='etiqueta_crear'),
    path('etiquetas/<int:pk>/', views.EtiquetaDetailView.as_view(), name='etiqueta_detalle'),
    path('etiquetas/<int:pk>/editar/', views.EtiquetaUpdateView.as_view(), name='etiqueta_editar'),
    path('etiquetas/<int:pk>/eliminar/', views.EtiquetaDeleteView.as_view(), name='etiqueta_eliminar'),

  
    
    path('entradas/', views.EntradaListView.as_view(), name='entrada_lista'),
    path('entradas/nueva/', views.EntradaCreateView.as_view(), name='entrada_crear'),
    path('entradas/<int:pk>/', views.EntradaDetailView.as_view(), name='entrada_detalle'),
    path('entradas/<int:pk>/editar/', views.EntradaUpdateView.as_view(), name='entrada_editar'),
    path('entradas/<int:pk>/eliminar/', views.EntradaDeleteView.as_view(), name='entrada_eliminar'),
    path('entradas/<int:pk>/cambiar_estado/', views.CambiarEstadoView.as_view(), name='entrada_cambiar_estado'),

    
    
    path('historial/', views.HistorialListView.as_view(), name='historial_lista'),
    path('historial/nuevo/', views.HistorialCreateView.as_view(), name='historial_crear'),
    path('historial/<int:pk>/', views.HistorialDetailView.as_view(), name='historial_detalle'),
    path('historial/<int:pk>/editar/', views.HistorialUpdateView.as_view(), name='historial_editar'),
    path('historial/<int:pk>/eliminar/', views.HistorialDeleteView.as_view(), name='historial_eliminar'),

    path('grupos/', views.ListadoGrupos.as_view(), name='grupo_lista'),
    path('grupos/nuevo/', views.CrearGrupo.as_view(), name='grupo_crear'),
    path('grupos/<int:pk>/editar/', views.ActualizarGrupo.as_view(), name='grupo_editar'),
    path('grupos/<int:pk>/eliminar/', views.EliminarGrupo.as_view(), name='grupo_eliminar'),

   
    path('salir/', views.salir, name='salir'),

   
    path('', include(enrutador.urls)),
]
