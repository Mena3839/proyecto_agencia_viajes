# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Cliente(models.Model):
    id_cliente = models.AutoField(db_column='id_Cliente', primary_key=True)  # Field name made lowercase.
    nombre = models.CharField(db_column='Nombre', max_length=60)  # Field name made lowercase.
    apellido_paterno = models.CharField(db_column='Apellido_paterno', max_length=60)  # Field name made lowercase.
    apellido_materno = models.CharField(db_column='Apellido_materno', max_length=45, blank=True, null=True)  # Field name made lowercase.
    telefono = models.CharField(db_column='Telefono', max_length=20)  # Field name made lowercase.
    correo = models.CharField(db_column='Correo', unique=True, max_length=45)  # Field name made lowercase.
    fecha_nacimiento = models.DateField(db_column='Fecha_nacimiento')  # Field name made lowercase.
    fecha_registro = models.DateField(db_column='Fecha_registro')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'cliente'


class Destino(models.Model):
    id_destino = models.AutoField(db_column='id_Destino', primary_key=True)  # Field name made lowercase.
    nombre = models.CharField(db_column='Nombre', max_length=100)  # Field name made lowercase.
    ciudad = models.CharField(db_column='Ciudad', max_length=100)  # Field name made lowercase.
    estado_region = models.CharField(db_column='Estado_Region', max_length=100)  # Field name made lowercase.
    pais = models.CharField(db_column='Pais', max_length=100)  # Field name made lowercase.
    descripcion = models.TextField(db_column='Descripcion', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'destino'


class DetalleReservacion(models.Model):
    id_detalle = models.AutoField(db_column='id_Detalle', primary_key=True)  # Field name made lowercase.
    id_reservacion = models.ForeignKey('Reservacion', models.DO_NOTHING, db_column='id_Reservacion')  # Field name made lowercase.
    id_paquete = models.ForeignKey('PaqueteTuristico', models.DO_NOTHING, db_column='Id_Paquete')  # Field name made lowercase.
    cantidad = models.IntegerField(db_column='Cantidad')  # Field name made lowercase.
    precio_unitario = models.DecimalField(db_column='Precio_unitario', max_digits=10, decimal_places=2)  # Field name made lowercase.
    subtotal = models.DecimalField(db_column='Subtotal', max_digits=10, decimal_places=2)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'detalle_reservacion'


class Pago(models.Model):
    id_pago = models.AutoField(db_column='id_Pago', primary_key=True)  # Field name made lowercase.
    id_reservacion = models.ForeignKey('Reservacion', models.DO_NOTHING, db_column='id_Reservacion')  # Field name made lowercase.
    fecha_pago = models.DateTimeField(db_column='Fecha_pago')  # Field name made lowercase.
    monto = models.DecimalField(db_column='Monto', max_digits=10, decimal_places=2)  # Field name made lowercase.
    metodo_pago = models.CharField(db_column='Metodo_pago', max_length=30)  # Field name made lowercase.
    referencia = models.CharField(db_column='Referencia', unique=True, max_length=100, blank=True, null=True)  # Field name made lowercase.
    estado = models.CharField(db_column='Estado', max_length=20)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'pago'


class PaqueteTuristico(models.Model):
    id_paquete = models.AutoField(primary_key=True)
    nombre = models.CharField(db_column='Nombre', max_length=100)  # Field name made lowercase.
    descripcion = models.TextField(db_column='Descripcion')  # Field name made lowercase.
    destino = models.CharField(db_column='Destino', max_length=100)  # Field name made lowercase.
    duracion_dias = models.IntegerField(db_column='Duracion_dias')  # Field name made lowercase.
    precio_base = models.DecimalField(db_column='Precio_base', max_digits=10, decimal_places=2)  # Field name made lowercase.
    fecha_inicio = models.DateField(db_column='Fecha_inicio', blank=True, null=True)  # Field name made lowercase.
    fecha_fin = models.DateField(db_column='Fecha_fin', blank=True, null=True)  # Field name made lowercase.
    estado = models.CharField(db_column='Estado', max_length=20)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'paquete_turistico'


class Proveedor(models.Model):
    id_proveedor = models.AutoField(db_column='id_Proveedor', primary_key=True)  # Field name made lowercase.
    razon_social = models.CharField(db_column='Razon_social', unique=True, max_length=120)  # Field name made lowercase.
    tipo_proveedor = models.CharField(db_column='Tipo_proveedor', max_length=30)  # Field name made lowercase.
    telefono = models.CharField(db_column='Telefono', max_length=20)  # Field name made lowercase.
    correo = models.CharField(db_column='Correo', unique=True, max_length=100)  # Field name made lowercase.
    direccion = models.CharField(db_column='Direccion', max_length=200, blank=True, null=True)  # Field name made lowercase.
    estado = models.CharField(db_column='Estado', max_length=20)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'proveedor'


class Reservacion(models.Model):
    id_reservacion = models.AutoField(db_column='id_Reservacion', primary_key=True)  # Field name made lowercase.
    id_cliente = models.ForeignKey(Cliente, models.DO_NOTHING, db_column='id_Cliente')  # Field name made lowercase.
    id_agente = models.ForeignKey('AgenteVentas', models.DO_NOTHING, db_column='id_Agente')  # Field name made lowercase.
    fecha_reservacion = models.DateTimeField(db_column='Fecha_reservacion')  # Field name made lowercase.
    fecha_viaje = models.DateField(db_column='Fecha_viaje')  # Field name made lowercase.
    cantidad_personas = models.IntegerField(db_column='Cantidad_personas')  # Field name made lowercase.
    total_pago = models.DecimalField(db_column='Total_pago', max_digits=10, decimal_places=2)  # Field name made lowercase.
    estado = models.CharField(db_column='Estado', max_length=20)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'reservacion'


class ServicioTuristico(models.Model):
    id_servicio = models.AutoField(db_column='id_Servicio', primary_key=True)  # Field name made lowercase.
    id_proveedor = models.ForeignKey(Proveedor, models.DO_NOTHING, db_column='id_Proveedor')  # Field name made lowercase.
    nombre = models.CharField(db_column='Nombre', max_length=100)  # Field name made lowercase.
    tipo_servicio = models.CharField(db_column='Tipo_servicio', max_length=30)  # Field name made lowercase.
    descripcion = models.TextField(db_column='Descripcion', blank=True, null=True)  # Field name made lowercase.
    precio = models.DecimalField(db_column='Precio', max_digits=10, decimal_places=2)  # Field name made lowercase.
    estado = models.CharField(db_column='Estado', max_length=20)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'servicio_turistico'

class AgenteVentas(models.Model):
    id_agente = models.AutoField(primary_key=True)
    nombre = models.CharField(db_column='Nombre', max_length=60)  # Field name made lowercase.
    apellido_paterno = models.CharField(db_column='Apellido_paterno', max_length=60)  # Field name made lowercase.
    apellido_materno = models.CharField(db_column='Apellido_materno', max_length=60, blank=True, null=True)  # Field name made lowercase.
    telefono = models.CharField(db_column='Telefono', max_length=20)  # Field name made lowercase.
    correo = models.CharField(db_column='Correo', unique=True, max_length=100)  # Field name made lowercase.
    fecha_contratacion = models.DateField(db_column='Fecha_contratacion')  # Field name made lowercase.
    estado = models.CharField(db_column='Estado', max_length=20)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'agente_ventas'
