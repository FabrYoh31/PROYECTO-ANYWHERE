from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from .forms import TareaForm
from .models import Tarea
from django.utils import timezone

# Create your views here.

def v_paginainicio(request):
    return render(request, 'paginainicio.html')

def v_paginaregistro(request):
    if request.method == 'GET':
        return render(request, 'paginaregistro.html', {'form': UserCreationForm})
    else:
        if request.POST['password1'] == request.POST['password2']:
            try:
                usuario = User.objects.create_user(username=request.POST['username'], 
                                                   password=request.POST['password1'])
                usuario.save()
                login(request, usuario)
                return redirect('tareas')
            except IntegrityError:
                return render(request, 
                              'paginaregistro.html', 
                              {'form': UserCreationForm, 'error': 'El nombre de usuario ya existe'}
                            )
        return render(request, 
                      'paginaregistro.html', 
                      {'form': UserCreationForm, 'error': 'Las contraseñas no coinciden'}
                    )

@login_required
def v_tareas(request):
    tareas = Tarea.objects.filter(usuario = request.user, fechaCompletado__isnull=True)
    return render(request, 'tareas.html', {'tareas': tareas, 'pagina': 'Tareas Pendientes'})

@login_required
def v_tareasCompletadas(request):
    tareas = Tarea.objects.filter(usuario = request.user, fechaCompletado__isnull = False).order_by('-fechaCompletado')
    return render(request, 'tareas.html', {'tareas': tareas, 'pagina': 'Tareas Completadas'})

@login_required
def v_cerrarSesion(request):
    logout(request)
    return redirect('pagina inicial')

def v_iniciarSesion(request):
    if request.method == 'GET':
        return render(request, 'iniciarsesion.html', 
                      {'form': AuthenticationForm})
    else:
        usuario = authenticate(request,
                                username=request.POST['username'], 
                                password=request.POST['password']
                            )
        if usuario is None:
            return render(request, 'iniciarsesion.html', 
                          {'form': AuthenticationForm, 'error': 'El nombre de usuario o la contraseña son incorrectos'}
                        )
        else:
            login(request, usuario)
            return redirect('tareas')

@login_required    
def v_crearTarea(request):
    if request.method == 'GET':
        return render(request, 'creartarea.html', 
                      {'form': TareaForm}
                    )
    else:
        try:
            form = TareaForm(request.POST)
            nueva_tarea = form.save(commit=False)
            nueva_tarea.usuario = request.user
            nueva_tarea.save()
            return redirect('tareas')
        except ValueError:
            return render(request, 'creartarea.html', 
                          {'form': TareaForm, 'error': 'Por favor, proporcione datos válidos'}
                        )

@login_required
def v_detalleTarea(request, tarea_id):
    if request.method == 'GET':
        tarea = get_object_or_404(Tarea, pk = tarea_id, usuario = request.user)
        form = TareaForm(instance = tarea)
        return render(request, 'detalletarea.html', {'tarea': tarea, 'form': form})
    else:
        try:
            tarea = get_object_or_404(Tarea, pk = tarea_id, usuario = request.user)
            form = TareaForm(request.POST, instance = tarea)
            form.save()
            return redirect('tareas')
        except ValueError:
            return render(request, 'detalletarea.html', {'tarea': tarea, 'form': form, 'error': 'Error al actualizar la tarea'})

@login_required
def v_completarTarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, pk=tarea_id, usuario = request.user)
    if request.method == 'POST':
        tarea.fechaCompletado = timezone.now()
        tarea.save()
        return redirect('tareas')

@login_required
def v_eliminarTarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, pk=tarea_id, usuario=request.user)
    if request.method == 'POST':
        tarea.delete()
        return redirect('tareas')
