from django.urls import path
from . import views

urlpatterns = [
    # Página principal
    path('', views.inicio, name='inicio'),
    
    # Servicios
    path('servicios/', views.servicios_lista, name='servicios_lista'),
    path('servicios/agregar/', views.servicio_agregar, name='servicio_agregar'),
    path('servicios/editar/<int:id>/', views.servicio_editar, name='servicio_editar'),
    path('servicios/eliminar/<int:id>/', views.servicio_eliminar, name='servicio_eliminar'),
    path('servicios/detalle/<int:id>/', views.servicio_detalle, name='servicio_detalle'),
    
    # Empleados
    path('empleados/', views.empleados_lista, name='empleados_lista'),
    path('empleados/agregar/', views.empleado_agregar, name='empleado_agregar'),
    path('empleados/editar/<int:id>/', views.empleado_editar, name='empleado_editar'),
    path('empleados/eliminar/<int:id>/', views.empleado_eliminar, name='empleado_eliminar'),
    path('empleados/detalle/<int:id>/', views.empleado_detalle, name='empleado_detalle'),
    
    # Clientes
    path('clientes/', views.clientes_lista, name='clientes_lista'),
    path('clientes/agregar/', views.cliente_agregar, name='cliente_agregar'),
    path('clientes/editar/<int:id>/', views.cliente_editar, name='cliente_editar'),
    path('clientes/eliminar/<int:id>/', views.cliente_eliminar, name='cliente_eliminar'),
    path('clientes/detalle/<int:id>/', views.cliente_detalle, name='cliente_detalle'),
    
    # Proveedores
    path('proveedores/', views.proveedores_lista, name='proveedores_lista'),
    path('proveedores/agregar/', views.proveedor_agregar, name='proveedor_agregar'),
    path('proveedores/editar/<int:id>/', views.proveedor_editar, name='proveedor_editar'),
    path('proveedores/eliminar/<int:id>/', views.proveedor_eliminar, name='proveedor_eliminar'),
    path('proveedores/detalle/<int:id>/', views.proveedor_detalle, name='proveedor_detalle'),
    
    # Productos
    path('productos/', views.productos_lista, name='productos_lista'),
    path('productos/agregar/', views.producto_agregar, name='producto_agregar'),
    path('productos/editar/<int:id>/', views.producto_editar, name='producto_editar'),
    path('productos/eliminar/<int:id>/', views.producto_eliminar, name='producto_eliminar'),
    path('productos/detalle/<int:id>/', views.producto_detalle, name='producto_detalle'),
]