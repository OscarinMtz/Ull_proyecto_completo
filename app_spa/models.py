from django.db import models

class Servicios(models.Model):
    id_servicios = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    duracion = models.IntegerField(help_text="Duración en minutos")
    tipo_servicio = models.CharField(max_length=100)
    imagen = models.ImageField(upload_to='servicios/', blank=True, null=True)
    
    def __str__(self):
        return self.nombre
    
    def total_empleados(self):
        return self.empleados.count()
    
    def total_clientes(self):
        return self.clientes.count()
    
    def total_productos(self):
        return self.productos_utilizados.count()
    
    class Meta:
        verbose_name = 'Servicio'
        verbose_name_plural = 'Servicios'

class Empleados(models.Model):
    id_empleados = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)
    telefono = models.CharField(max_length=15)  # Cambiado a CharField
    cargo = models.CharField(max_length=100)
    servicio = models.ForeignKey(Servicios, on_delete=models.CASCADE, related_name='empleados')
    
    def __str__(self):
        return f"{self.nombre} {self.apellido}"
    
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"
    
    class Meta:
        verbose_name = 'Empleado'
        verbose_name_plural = 'Empleados'

class Proveedores(models.Model):
    id_proveedores = models.AutoField(primary_key=True)
    nombre_empresa = models.CharField(max_length=200)
    contacto = models.CharField(max_length=100)
    telefono = models.CharField(max_length=15)  # Cambiado a CharField
    email = models.EmailField(max_length=100)
    direccion = models.TextField()
    especialidad = models.CharField(max_length=100)
    fecha_registro = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return self.nombre_empresa
    
    def total_productos(self):
        return self.productos.count()
    
    class Meta:
        verbose_name = 'Proveedor'
        verbose_name_plural = 'Proveedores'

class Productos(models.Model):
    TIPO_PRODUCTO = [
        ('cosmetico', 'Cosmético'),
        ('equipo', 'Equipo'),
        ('material', 'Material'),
        ('herramienta', 'Herramienta'),
        ('otros', 'Otros'),
    ]
    
    id_productos = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True, null=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    tipo_producto = models.CharField(max_length=20, choices=TIPO_PRODUCTO)
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)
    proveedor = models.ForeignKey(Proveedores, on_delete=models.CASCADE, related_name='productos')
    
    # Relación con servicios (qué servicios usan este producto)
    servicios = models.ManyToManyField(Servicios, blank=True, related_name='productos_utilizados')
    
    def __str__(self):
        return self.nombre
    
    def total_servicios(self):
        return self.servicios.count()
    
    def total_clientes_interesados(self):
        return self.clientes_interesados.count()
    
    def estado_stock(self):
        if self.stock > 10:
            return 'alto'
        elif self.stock > 0:
            return 'medio'
        else:
            return 'bajo'
    
    class Meta:
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'

class Clientes(models.Model):
    id_clientes = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    telefono = models.CharField(max_length=15)  # Cambiado a CharField
    fecha_registro = models.DateField(auto_now_add=True)
    alergias = models.TextField(blank=True, null=True)
    preferencias = models.TextField(blank=True, null=True)
    
    # Relaciones
    servicios = models.ManyToManyField(Servicios, blank=True, related_name='clientes')
    productos_interes = models.ManyToManyField(Productos, blank=True, related_name='clientes_interesados')
    
    def __str__(self):
        return f"{self.nombre} {self.apellido}"
    
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"
    
    def total_servicios(self):
        return self.servicios.count()
    
    def total_productos_interes(self):
        return self.productos_interes.count()
    
    def tiempo_como_cliente(self):
        from django.utils import timezone
        return (timezone.now().date() - self.fecha_registro).days
    
    class Meta:
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'