from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Usuario
from datetime import datetime

def inicio_usuario(request):
    usuarios = Usuario.objects.all()
    return render(request, 'usuario/ver_usuario.html', {'usuarios': usuarios})

def agregar_usuario(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        email = request.POST.get('email')
        telefono = request.POST.get('telefono')
        pais = request.POST.get('pais')
        saldo_disponible = request.POST.get('saldo_disponible', 0.00)
        
        usuario = Usuario(
            nombre=nombre,
            apellido=apellido,
            email=email,
            telefono=telefono,
            pais=pais,
            saldo_disponible=saldo_disponible
        )
        usuario.save()
        return redirect('inicio_usuario')
    
    return render(request, 'usuario/agregar_usuario.html')

def actualizar_usuario(request, usuario_id):
    usuario = get_object_or_404(Usuario, id=usuario_id)
    return render(request, 'usuario/actualizar_usuario.html', {'usuario': usuario})

def realizar_actualizacion_usuario(request, usuario_id):
    if request.method == 'POST':
        usuario = get_object_or_404(Usuario, id=usuario_id)
        usuario.nombre = request.POST.get('nombre')
        usuario.apellido = request.POST.get('apellido')
        usuario.email = request.POST.get('email')
        usuario.telefono = request.POST.get('telefono')
        usuario.pais = request.POST.get('pais')
        usuario.saldo_disponible = request.POST.get('saldo_disponible', 0.00)
        usuario.save()
        return redirect('inicio_usuario')
    
    return redirect('inicio_usuario')

def borrar_usuario(request, usuario_id):
    usuario = get_object_or_404(Usuario, id=usuario_id)
    if request.method == 'POST':
        usuario.delete()
        return redirect('inicio_usuario')
    
    return render(request, 'usuario/borrar_usuario.html', {'usuario': usuario})

def inicio(request):
    return render(request, 'inicio.html')