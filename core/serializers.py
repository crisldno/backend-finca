from rest_framework import serializers
from .models import *


class TrabajadorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trabajador
        fields = '__all__'


class DetallePagoSerializer(serializers.ModelSerializer):
    class Meta:
        model = DetallePago
        fields = ['fecha', 'valor']


class PagoTrabajadorSerializer(serializers.ModelSerializer):
    trabajador_info = TrabajadorSerializer(source='trabajador', read_only=True)
    detalles = DetallePagoSerializer(many=True)
    total = serializers.SerializerMethodField()

    class Meta:
        model = PagoTrabajador
        fields = ['trabajador', 'trabajador_info', 'detalles', 'total']

    def get_total(self, obj):
        return obj.total()


class GastoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gasto
        exclude = ['planilla']


class IngresoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ingreso
        exclude = ['planilla']


class ProduccionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Produccion
        exclude = ['planilla']


class PlanillaSerializer(serializers.ModelSerializer):
    gastos = GastoSerializer(many=True)
    ingresos = IngresoSerializer(many=True)
    producciones = ProduccionSerializer(many=True)
    pagos = PagoTrabajadorSerializer(many=True)
    total_gastos = serializers.SerializerMethodField()
    total_ingresos = serializers.SerializerMethodField()
    balance = serializers.SerializerMethodField()

    class Meta:
        model = Planilla
        fields = [
            'id',
            'fecha',
            'gastos',
            'ingresos',
            'producciones',
            'pagos',
            'total_gastos',
            'total_ingresos',
            'balance'
        ]

    def get_total_gastos(self, obj):
        return obj.total_gastos()

    def get_total_ingresos(self, obj):
        return obj.total_ingresos()

    def get_balance(self, obj):
        return obj.balance()
    
    def validate_fecha(self, value):
        instance = self.instance

        queryset = Planilla.objects.filter(fecha=value)

        if instance:
            queryset = queryset.exclude(id=instance.id)

        if queryset.exists():
            raise serializers.ValidationError("Ya existe una planilla con esta fecha.")

        return value



    def create(self, validated_data):
        gastos_data = validated_data.pop('gastos')
        ingresos_data = validated_data.pop('ingresos')
        producciones_data = validated_data.pop('producciones')
        pagos_data = validated_data.pop('pagos')

        planilla = Planilla.objects.create(**validated_data)

        # Crear gastos
        for gasto in gastos_data:
            Gasto.objects.create(planilla=planilla, **gasto)

        # Crear ingresos
        for ingreso in ingresos_data:
            Ingreso.objects.create(planilla=planilla, **ingreso)

        # Crear producción
        for prod in producciones_data:
            Produccion.objects.create(planilla=planilla, **prod)

        # Crear pagos
        for pago_data in pagos_data:
            detalles_data = pago_data.pop('detalles', [])

            pago_obj = PagoTrabajador.objects.create(
                planilla=planilla,
                trabajador=pago_data['trabajador']
            )

            for detalle in detalles_data:
                DetallePago.objects.create(
                pago=pago_obj,
                fecha=detalle['fecha'],
                valor=detalle['valor']
            )

        return planilla