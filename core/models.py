from django.db import models

# --------------------
# GASTOS
# --------------------
class Gasto(models.Model):
    planilla = models.ForeignKey('Planilla', on_delete=models.CASCADE, related_name='gastos')

    concepto = models.CharField(max_length=255)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateField()
    tipo = models.CharField(max_length=20, choices=[
        ('normal', 'Normal'),
        ('liquidacion', 'Liquidación'),
    ], default='normal')
    observaciones = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.concepto} - {self.fecha} - {self.valor}"


# --------------------
# INGRESOS
# --------------------
class Ingreso(models.Model):
    planilla = models.ForeignKey('Planilla', on_delete=models.CASCADE, related_name='ingresos')

    concepto = models.CharField(max_length=255)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateField()
    observaciones = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.concepto} - {self.fecha} - {self.valor}"


# --------------------
# PRODUCCION
# --------------------
class Produccion(models.Model):
    planilla = models.ForeignKey('Planilla', on_delete=models.CASCADE, related_name='producciones')

    kilos = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateField()
    observaciones = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.kilos} kg - {self.fecha}"


# --------------------
# TRABAJADORES
# --------------------
class Trabajador(models.Model):
    nombre = models.CharField(max_length=255)
    documento = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre


# --------------------
# PLANILLA
# --------------------
class Planilla(models.Model):
    fecha = models.DateField(
        unique=True,
        error_messages={
            'unique': 'Ya existe una planilla con esta fecha.'
        }
    )

    def total_gastos(self):
        total_gastos = sum(g.valor for g in self.gastos.all())
        total_nomina = sum(p.total() for p in self.pagos.all())
        return total_gastos + total_nomina

    def total_ingresos(self):
        return sum(i.valor for i in self.ingresos.all())

    def balance(self):
        return self.total_ingresos() - self.total_gastos()

    def __str__(self):
        return f"Planilla - {self.fecha}"


# --------------------
# PAGOS TRABAJADORES
# --------------------

class PagoTrabajador(models.Model):
    trabajador = models.ForeignKey(Trabajador, on_delete=models.CASCADE)
    planilla = models.ForeignKey(Planilla, on_delete=models.CASCADE, related_name='pagos')

    def total(self):
        return sum((d.valor for d in self.detalles.all()), 0)

class DetallePago(models.Model):
    pago = models.ForeignKey(PagoTrabajador, on_delete=models.CASCADE, related_name='detalles')
    
    fecha = models.DateField()
    valor = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.fecha} - {self.valor}"