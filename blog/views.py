from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import AutorForm, BuscarPostForm, CategoriaForm, PostForm
from .models import Autor, Categoria, Post


def home(request):
    posts = Post.objects.select_related('autor', 'categoria').all()[:6]
    context = {
        'posts': posts,
        'total_posts': Post.objects.count(),
        'total_autores': Autor.objects.count(),
        'total_categorias': Categoria.objects.count(),
    }
    return render(request, 'blog/home.html', context)


def about(request):
    return render(request, 'blog/about.html')


class PageListView(ListView):
    model = Post
    template_name = 'blog/lista_posts.html'
    context_object_name = 'posts'

    def get_queryset(self):
        query = self.request.GET.get('q', '').strip()
        queryset = Post.objects.select_related('autor', 'categoria').all()
        if query:
            queryset = queryset.filter(
                Q(titulo__icontains=query)
                | Q(subtitulo__icontains=query)
                | Q(resumen__icontains=query)
                | Q(contenido__icontains=query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['consulta'] = self.request.GET.get('q', '').strip()
        return context


class PageDetailView(DetailView):
    model = Post
    template_name = 'blog/detalle_post.html'
    context_object_name = 'post'


class PageCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/form_post.html'
    success_url = reverse_lazy('pages')

    def form_valid(self, form):
        form.instance.creado_por = self.request.user
        response = super().form_valid(form)
        messages.success(self.request, f'Page "{self.object.titulo}" creada correctamente.')
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo_pagina'] = 'Nueva Page'
        return context


class PageUpdateView(LoginRequiredMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/form_post.html'
    success_url = reverse_lazy('pages')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, f'Page "{self.object.titulo}" actualizada correctamente.')
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo_pagina'] = 'Editar Page'
        return context


class PageDeleteView(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = 'blog/confirmar_borrar_post.html'
    context_object_name = 'post'
    success_url = reverse_lazy('pages')

    def form_valid(self, form):
        messages.success(self.request, f'Page "{self.object.titulo}" eliminada correctamente.')
        return super().form_valid(form)


def lista_autores(request):
    autores = Autor.objects.all()
    return render(request, 'blog/lista_autores.html', {'autores': autores})


def crear_autor(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            autor = form.save()
            messages.success(request, f'Autor "{autor.nombre_completo()}" creado correctamente.')
            return redirect('lista_autores')
    else:
        form = AutorForm()
    return render(request, 'blog/form_autor.html', {'form': form, 'titulo_pagina': 'Nuevo Autor'})


def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'blog/lista_categorias.html', {'categorias': categorias})


def crear_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            categoria = form.save()
            messages.success(request, f'Categoría "{categoria.nombre}" creada correctamente.')
            return redirect('lista_categorias')
    else:
        form = CategoriaForm()
    return render(request, 'blog/form_categoria.html', {'form': form, 'titulo_pagina': 'Nueva Categoría'})


def buscar_posts(request):
    form = BuscarPostForm(request.GET)
    resultados = []
    consulta = ''

    if form.is_valid():
        consulta = form.cleaned_data.get('consulta', '').strip()
        if consulta:
            resultados = Post.objects.filter(
                Q(titulo__icontains=consulta)
                | Q(subtitulo__icontains=consulta)
                | Q(resumen__icontains=consulta)
                | Q(contenido__icontains=consulta)
            ).distinct().select_related('autor', 'categoria')

    return render(request, 'blog/buscar.html', {
        'form': form,
        'resultados': resultados,
        'consulta': consulta,
    })
