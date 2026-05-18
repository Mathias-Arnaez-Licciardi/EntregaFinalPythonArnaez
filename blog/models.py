from django.db import models
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField
from datetime import date


class Categoria(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    descripcion = models.TextField(blank=True, verbose_name="Descripción")
    creada_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Autor(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    email = models.EmailField(unique=True, verbose_name="Email")
    bio = models.TextField(blank=True, verbose_name="Biografía")
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Autor"
        verbose_name_plural = "Autores"
        ordering = ['apellido', 'nombre']

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"


class Post(models.Model):
    titulo = models.CharField(max_length=200, verbose_name="Título")
    subtitulo = models.CharField(max_length=220, blank=True, verbose_name="Subtítulo")
    contenido = RichTextField(verbose_name="Contenido")
    resumen = models.CharField(max_length=300, blank=True, verbose_name="Resumen")
    imagen = models.ImageField(upload_to='pages/', blank=True, null=True, verbose_name="Imagen")
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name='posts', verbose_name="Autor")
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True, related_name='posts', verbose_name="Categoría")
    creado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='pages_creadas')
    fecha_publicacion = models.DateField(default=date.today, verbose_name="Fecha de publicación")
    publicado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Page"
        verbose_name_plural = "Pages"
        ordering = ['-fecha_publicacion', '-publicado_en']

    def __str__(self):
        return self.titulo
