from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Servicios, Empleados, Clientes, Proveedores, Productos
from .forms import ClienteForm, ProveedorForm, ProductoForm

# ==================== VISTAS GENERALES ====================
def inicio(request):
    total_servicios = Servicios.objects.count()
    total_empleados = Empleados.objects.count()
    total_clientes = Clientes.objects.count()
    total_proveedores = Proveedores.objects.count()
    total_productos = Productos.objects.count()
    
    ultimos_servicios = Servicios.objects.all()[:5]
    ultimos_empleados = Empleados.objects.select_related('servicio').all()[:5]
    ultimos_clientes = Clientes.objects.all()[:5]
    ultimos_proveedores = Proveedores.objects.all()[:5]
    ultimos_productos = Productos.objects.select_related('proveedor').all()[:5]
    
    context = {
        'total_servicios': total_servicios,
        'total_empleados': total_empleados,
        'total_clientes': total_clientes,
        'total_proveedores': total_proveedores,
        'total_productos': total_productos,
        'ultimos_servicios': ultimos_servicios,
        'ultimos_empleados': ultimos_empleados,
        'ultimos_clientes': ultimos_clientes,
        'ultimos_proveedores': ultimos_proveedores,
        'ultimos_productos': ultimos_productos,
    }
    return render(request, 'app_spa/inicio.html', context)

# ==================== VISTAS DE DETALLE ====================
def servicio_detalle(request, id):
    servicio = get_object_or_404(Servicios, id_servicios=id)
    return render(request, 'app_spa/servicios/detalle.html', {'servicio': servicio})

def empleado_detalle(request, id):
    empleado = get_object_or_404(Empleados, id_empleados=id)
    return render(request, 'app_spa/empleados/detalle.html', {'empleado': empleado})

def cliente_detalle(request, id):
    cliente = get_object_or_404(Clientes, id_clientes=id)
    return render(request, 'app_spa/clientes/detalle.html', {'cliente': cliente})

def proveedor_detalle(request, id):
    proveedor = get_object_or_404(Proveedores, id_proveedores=id)
    productos = proveedor.productos.all()
    return render(request, 'app_spa/proveedores/detalle.html', {
        'proveedor': proveedor,
        'productos': productos
    })

def producto_detalle(request, id):
    producto = get_object_or_404(Productos, id_productos=id)
    servicios = producto.servicios.all()
    clientes_interesados = producto.clientes_interesados.all()
    
    return render(request, 'app_spa/productos/detalle.html', {
        'producto': producto,
        'servicios': servicios,
        'clientes_interesados': clientes_interesados
    })

# ==================== VISTAS PARA CLIENTES ====================
def clientes_lista(request):
    clientes = Clientes.objects.prefetch_related('servicios', 'productos_interes').all()
    return render(request, 'app_spa/clientes/lista.html', {'clientes': clientes})

def cliente_agregar(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            try:
                cliente = form.save()
                messages.success(request, 'Cliente agregado correctamente!')
                return redirect('clientes_lista')
            except Exception as e:
                messages.error(request, f'Error al guardar cliente: {str(e)}')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
    else:
        form = ClienteForm()
    
    return render(request, 'app_spa/clientes/agregar.html', {'form': form})

def cliente_editar(request, id):
    cliente = get_object_or_404(Clientes, id_clientes=id)
    
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Cliente actualizado correctamente!')
                return redirect('clientes_lista')
            except Exception as e:
                messages.error(request, f'Error al actualizar cliente: {str(e)}')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
    else:
        form = ClienteForm(instance=cliente)
    
    return render(request, 'app_spa/clientes/editar.html', {'form': form, 'cliente': cliente})

def cliente_eliminar(request, id):
    cliente = get_object_or_404(Clientes, id_clientes=id)
    if request.method == 'POST':
        cliente.delete()
        messages.success(request, 'Cliente eliminado correctamente!')
        return redirect('clientes_lista')
    return render(request, 'app_spa/clientes/eliminar.html', {'cliente': cliente})

# ==================== VISTAS PARA PROVEEDORES ====================
def proveedores_lista(request):
    proveedores = Proveedores.objects.prefetch_related('productos').all()
    return render(request, 'app_spa/proveedores/lista.html', {'proveedores': proveedores})

def proveedor_agregar(request):
    if request.method == 'POST':
        form = ProveedorForm(request.POST)
        if form.is_valid():
            try:
                proveedor = form.save()
                messages.success(request, 'Proveedor agregado correctamente!')
                return redirect('proveedores_lista')
            except Exception as e:
                messages.error(request, f'Error al guardar proveedor: {str(e)}')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
    else:
        form = ProveedorForm()
    
    return render(request, 'app_spa/proveedores/agregar.html', {'form': form})

def proveedor_editar(request, id):
    proveedor = get_object_or_404(Proveedores, id_proveedores=id)
    
    if request.method == 'POST':
        form = ProveedorForm(request.POST, instance=proveedor)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Proveedor actualizado correctamente!')
                return redirect('proveedores_lista')
            except Exception as e:
                messages.error(request, f'Error al actualizar proveedor: {str(e)}')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
    else:
        form = ProveedorForm(instance=proveedor)
    
    return render(request, 'app_spa/proveedores/editar.html', {'form': form, 'proveedor': proveedor})

def proveedor_eliminar(request, id):
    proveedor = get_object_or_404(Proveedores, id_proveedores=id)
    if request.method == 'POST':
        proveedor.delete()
        messages.success(request, 'Proveedor eliminado correctamente!')
        return redirect('proveedores_lista')
    return render(request, 'app_spa/proveedores/eliminar.html', {'proveedor': proveedor})

# ==================== VISTAS PARA PRODUCTOS ====================
def productos_lista(request):
    productos = Productos.objects.select_related('proveedor').prefetch_related('servicios', 'clientes_interesados').all()
    return render(request, 'app_spa/productos/lista.html', {'productos': productos})

def producto_agregar(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                producto = form.save()
                messages.success(request, 'Producto agregado correctamente!')
                return redirect('productos_lista')
            except Exception as e:
                messages.error(request, f'Error al guardar producto: {str(e)}')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
    else:
        form = ProductoForm()
    
    return render(request, 'app_spa/productos/agregar.html', {'form': form})

def producto_editar(request, id):
    producto = get_object_or_404(Productos, id_productos=id)
    
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Producto actualizado correctamente!')
                return redirect('productos_lista')
            except Exception as e:
                messages.error(request, f'Error al actualizar producto: {str(e)}')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
    else:
        form = ProductoForm(instance=producto)
    
    return render(request, 'app_spa/productos/editar.html', {'form': form, 'producto': producto})

def producto_eliminar(request, id):
    producto = get_object_or_404(Productos, id_productos=id)
    if request.method == 'POST':
        producto.delete()
        messages.success(request, 'Producto eliminado correctamente!')
        return redirect('productos_lista')
    return render(request, 'app_spa/productos/eliminar.html', {'producto': producto})

# ==================== VISTAS PARA SERVICIOS ====================
def servicios_lista(request):
    servicios = Servicios.objects.prefetch_related('empleados', 'clientes', 'productos_utilizados').all()
    return render(request, 'app_spa/servicios/lista.html', {'servicios': servicios})

def servicio_agregar(request):
    productos = Productos.objects.all()
    if request.method == 'POST':
        try:
            servicio = Servicios(
                nombre=request.POST['nombre'],
                descripcion=request.POST.get('descripcion', ''),
                precio=request.POST['precio'],
                duracion=request.POST['duracion'],
                tipo_servicio=request.POST['tipo_servicio']
            )
            if 'imagen' in request.FILES:
                servicio.imagen = request.FILES['imagen']
            servicio.save()
            
            productos_ids = request.POST.getlist('productos')
            if productos_ids:
                servicio.productos_utilizados.set(productos_ids)
            
            messages.success(request, 'Servicio agregado correctamente!')
            return redirect('servicios_lista')
        except Exception as e:
            messages.error(request, f'Error al agregar servicio: {str(e)}')
    
    return render(request, 'app_spa/servicios/agregar.html', {'productos': productos})

def servicio_editar(request, id):
    servicio = get_object_or_404(Servicios, id_servicios=id)
    productos = Productos.objects.all()
    
    if request.method == 'POST':
        try:
            servicio.nombre = request.POST['nombre']
            servicio.descripcion = request.POST.get('descripcion', '')
            servicio.precio = request.POST['precio']
            servicio.duracion = request.POST['duracion']
            servicio.tipo_servicio = request.POST['tipo_servicio']
            
            if 'imagen' in request.FILES:
                servicio.imagen = request.FILES['imagen']
            
            servicio.save()
            productos_ids = request.POST.getlist('productos')
            servicio.productos_utilizados.set(productos_ids)
            
            messages.success(request, 'Servicio actualizado correctamente!')
            return redirect('servicios_lista')
        except Exception as e:
            messages.error(request, f'Error al actualizar servicio: {str(e)}')
    
    return render(request, 'app_spa/servicios/editar.html', {
        'servicio': servicio,
        'productos': productos
    })

def servicio_eliminar(request, id):
    servicio = get_object_or_404(Servicios, id_servicios=id)
    if request.method == 'POST':
        servicio.delete()
        messages.success(request, 'Servicio eliminado correctamente!')
        return redirect('servicios_lista')
    return render(request, 'app_spa/servicios/eliminar.html', {'servicio': servicio})

# ==================== VISTAS PARA EMPLEADOS ====================
def empleados_lista(request):
    empleados = Empleados.objects.select_related('servicio').all()
    return render(request, 'app_spa/empleados/lista.html', {'empleados': empleados})

def empleado_agregar(request):
    servicios = Servicios.objects.all()
    if request.method == 'POST':
        try:
            servicio = get_object_or_404(Servicios, id_servicios=request.POST['servicio'])
            
            empleado = Empleados(
                nombre=request.POST['nombre'],
                apellido=request.POST['apellido'],
                especialidad=request.POST['especialidad'],
                telefono=request.POST['telefono'],
                cargo=request.POST['cargo'],
                servicio=servicio
            )
            empleado.save()
            messages.success(request, 'Empleado agregado correctamente!')
            return redirect('empleados_lista')
        except Exception as e:
            messages.error(request, f'Error al agregar empleado: {str(e)}')
    
    return render(request, 'app_spa/empleados/agregar.html', {'servicios': servicios})

def empleado_editar(request, id):
    empleado = get_object_or_404(Empleados, id_empleados=id)
    servicios = Servicios.objects.all()
    
    if request.method == 'POST':
        try:
            servicio = get_object_or_404(Servicios, id_servicios=request.POST['servicio'])
            
            empleado.nombre = request.POST['nombre']
            empleado.apellido = request.POST['apellido']
            empleado.especialidad = request.POST['especialidad']
            empleado.telefono = request.POST['telefono']
            empleado.cargo = request.POST['cargo']
            empleado.servicio = servicio
            empleado.save()
            
            messages.success(request, 'Empleado actualizado correctamente!')
            return redirect('empleados_lista')
        except Exception as e:
            messages.error(request, f'Error al actualizar empleado: {str(e)}')
    
    return render(request, 'app_spa/empleados/editar.html', {
        'empleado': empleado,
        'servicios': servicios
    })

def empleado_eliminar(request, id):
    empleado = get_object_or_404(Empleados, id_empleados=id)
    if request.method == 'POST':
        empleado.delete()
        messages.success(request, 'Empleado eliminado correctamente!')
        return redirect('empleados_lista')
    return render(request, 'app_spa/empleados/eliminar.html', {'empleado': empleado})