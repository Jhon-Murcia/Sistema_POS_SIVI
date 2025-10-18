from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .forms import RegistroForm, LoginForm
from django.contrib.auth.models import User, Group
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto

def iniciar_sesion(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            usuario = form.get_user()
            login(request, usuario)
            # 🔹 Redirige al menú principal después de iniciar sesión correctamente
            return redirect('menu_principal')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')
    else:
        form = LoginForm()

    return render(request, 'autenticacion/login.html', {'form': form})


def registro_view(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            usuario = form.save()

            # Obtener el grupo seleccionado en el formulario
            grupo_seleccionado = form.cleaned_data.get('grupo')

            try:
                # Intentar obtener el grupo si ya existe
                grupo = Group.objects.get(name=grupo_seleccionado)
                usuario.groups.add(grupo)
            except Group.DoesNotExist:
                # Opcional: puedes crear el grupo si no existe o mostrar un mensaje
                messages.warning(request, f"El grupo '{grupo_seleccionado}' no existe. El usuario fue creado sin grupo.")

            messages.success(request, '¡Registro exitoso! Ya puedes iniciar sesión.')
            return redirect('login')
    else:
        form = RegistroForm()

    return render(request, 'autenticacion/registro.html', {'form': form})


@login_required
def dashboard(request):
    return render(request, 'autenticacion/dashboard.html')


def login_como_invitado(request):
    if request.method == 'POST':
        # Crear o reutilizar usuario invitado
        invitado, creado = User.objects.get_or_create(username='invitado')
        if creado:
            invitado.set_password('invitado1234')  # Solo para pruebas. No usar en producción.
            invitado.save()

        login(request, invitado)
        # 🔹 También redirige al menú principal cuando entra como invitado
        return redirect('menu_principal')
    else:
        return redirect('login')


def inventario(request):
    productos = Producto.objects.all()
    return render(request, "autenticacion/inventario.html", {"productos": productos})

# Agregar producto
def agregar_producto(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        descripcion = request.POST.get("descripcion")
        precio = request.POST.get("precio")
        cantidad = request.POST.get("cantidad")
        Producto.objects.create(nombre=nombre, descripcion=descripcion, precio=precio, cantidad=cantidad)
        return redirect("inventario")
    return render(request, "autenticacion/agregar_producto.html")

# Editar producto
def editar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    if request.method == "POST":
        producto.nombre = request.POST.get("nombre")
        producto.descripcion = request.POST.get("descripcion")
        producto.precio = request.POST.get("precio")
        producto.cantidad = request.POST.get("cantidad")
        producto.save()
        return redirect("inventario")
    return render(request, "autenticacion/editar_producto.html", {"producto": producto})

# Eliminar producto
def eliminar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    producto.delete()
    return redirect("inventario")
