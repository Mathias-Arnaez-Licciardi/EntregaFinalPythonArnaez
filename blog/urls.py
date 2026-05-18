from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),

    path('pages/', views.PageListView.as_view(), name='pages'),
    path('pages/<int:pk>/', views.PageDetailView.as_view(), name='page_detail'),
    path('pages/nuevo/', views.PageCreateView.as_view(), name='page_create'),
    path('pages/<int:pk>/editar/', views.PageUpdateView.as_view(), name='page_update'),
    path('pages/<int:pk>/borrar/', views.PageDeleteView.as_view(), name='page_delete'),

    # Compatibilidad con las URLs de la tercera entrega.
    path('posts/', views.PageListView.as_view(), name='lista_posts'),
    path('posts/<int:pk>/', views.PageDetailView.as_view(), name='detalle_post'),
    path('posts/nuevo/', views.PageCreateView.as_view(), name='crear_post'),

    # Autores
    path('autores/', views.lista_autores, name='lista_autores'),
    path('autores/nuevo/', views.crear_autor, name='crear_autor'),

    # Categorías
    path('categorias/', views.lista_categorias, name='lista_categorias'),
    path('categorias/nueva/', views.crear_categoria, name='crear_categoria'),

    # Búsqueda
    path('buscar/', views.buscar_posts, name='buscar_posts'),
]
