from django.contrib import admin
from .models import *

class GastoInline(admin.TabularInline):
    model = Gasto
    extra = 1

class IngresoInline(admin.TabularInline):
    model = Ingreso
    extra = 1

class ProduccionInline(admin.TabularInline):
    model = Produccion
    extra = 1

class PagoTrabajadorInline(admin.TabularInline):
    model = PagoTrabajador
    extra = 1

@admin.register(Planilla)
class PlanillaAdmin(admin.ModelAdmin):
    inlines = [GastoInline, IngresoInline, ProduccionInline, PagoTrabajadorInline]

# 👇 ESTA LÍNEA TE FALTABA
admin.site.register(Trabajador)
admin.site.register(PagoTrabajador)
admin.site.register(DetallePago)