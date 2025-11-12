from django.contrib import admin
from .models import Servicios, Empleados, Clientes, Proveedores, Productos

@admin.register(Servicios)
class ServiciosAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'precio', 'duracion', 'tipo_servicio', 'total_empleados', 'total_clientes', 'total_productos']
    search_fields = ['nombre', 'tipo_servicio']
    list_filter = ['tipo_servicio']
    # ELIMINAR filter_horizontal porque productos_utilizados es una relación inversa

@admin.register(Empleados)
class EmpleadosAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'apellido', 'cargo', 'servicio', 'telefono']
    list_filter = ['cargo', 'servicio']
    search_fields = ['nombre', 'apellido']

@admin.register(Clientes)
class ClientesAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'apellido', 'email', 'telefono', 'fecha_registro', 'total_servicios', 'total_productos_interes']
    list_filter = ['fecha_registro']
    search_fields = ['nombre', 'apellido', 'email']
    filter_horizontal = ['servicios', 'productos_interes']  # Estos SÍ son ManyToMany

@admin.register(Proveedores)
class ProveedoresAdmin(admin.ModelAdmin):
    list_display = ['nombre_empresa', 'contacto', 'telefono', 'email', 'especialidad', 'fecha_registro', 'total_productos']
    search_fields = ['nombre_empresa', 'contacto', 'especialidad']
    list_filter = ['especialidad', 'fecha_registro']

@admin.register(Productos)
class ProductosAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'precio', 'stock', 'tipo_producto', 'proveedor', 'total_servicios']
    list_filter = ['tipo_producto', 'proveedor']
    search_fields = ['nombre', 'descripcion']
    filter_horizontal = ['servicios']  # Este SÍ es ManyToMany

admin.site.site_header = "Administración SPA Completo"
admin.site.site_title = "Sistema SPA"
admin.site.index_title = "Bienvenido al Sistema de Administración SPA"