from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .forms import PostForm
from .models import Post


def inicio(request):
    publicaciones = Post.objects.filter(
        estado='publicado'
    ).order_by('-fecha_creacion')

    return render(request, 'posts/inicio.html', {
        'publicaciones': publicaciones
    })


def detalle(request, id):
    publicacion = get_object_or_404(
        Post,
        id=id,
        estado='publicado'
    )

    return render(request, 'posts/detalle.html', {
        'publicacion': publicacion
    })
    
@login_required
def crear_post(request):

    if request.method == 'POST':
        formulario = PostForm(request.POST, request.FILES)

        if formulario.is_valid():
            publicacion = formulario.save(commit=False)
            publicacion.autor = request.user
            publicacion.save()

            if publicacion.estado == 'publicado':
                return redirect('detalle', id=publicacion.id)

            return redirect('inicio')

    else:
        formulario = PostForm()

    return render(request, 'posts/crear_post.html', {
        'formulario': formulario
    })
def registro(request):

    if request.method == 'POST':
        formulario = UserCreationForm(request.POST)

        if formulario.is_valid():
            usuario = formulario.save()
            login(request, usuario)

            return redirect('inicio')

    else:
        formulario = UserCreationForm()

    return render(request, 'registration/registro.html', {
        'formulario': formulario
    })
@login_required
def editar_post(request, id):

    publicacion = get_object_or_404(
        Post,
        id=id,
        autor=request.user
    )

    if request.method == 'POST':
        formulario = PostForm(
            request.POST,
            request.FILES,
            instance=publicacion
        )

        if formulario.is_valid():
            formulario.save()
            return redirect('detalle', id=publicacion.id)

    else:
        formulario = PostForm(instance=publicacion)

    return render(request, 'posts/editar_post.html', {
        'formulario': formulario,
        'publicacion': publicacion
    })
@login_required
def eliminar_post(request, id):

    publicacion = get_object_or_404(
        Post,
        id=id,
        autor=request.user
    )

    if request.method == 'POST':
        publicacion.delete()
        return redirect('inicio')

    return render(request, 'posts/eliminar_post.html', {
        'publicacion': publicacion
    })
@login_required
def perfil(request):
    publicaciones = Post.objects.filter(
        autor=request.user
    ).order_by('-fecha_creacion')

    return render(request, 'posts/perfil.html', {
        'publicaciones': publicaciones
    })