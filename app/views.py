from django.shortcuts import render, redirect, get_object_or_404
from .models import Tarea

# 1. LISTAR Y CREAR
def lista_tareas(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        descripcion = request.POST.get('descripcion')
        if titulo:
            Tarea.objects.create(titulo=titulo, descripcion=descripcion)
        return redirect('lista_tareas')
    
    tareas = Tarea.objects.all().order_by('-fecha_creacion')
    return render(request, 'app/tareas.html', {'tareas': tareas})

# 2. MARCAR COMO COMPLETADA / ACTUALIZAR
def alternar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    tarea.completada = not tarea.completada
    tarea.save()
    return redirect('lista_tareas')

# 3. ELIMINAR
def eliminar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    tarea.delete()
    return redirect('lista_tareas')