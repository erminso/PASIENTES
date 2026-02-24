from rest_framework import serializers
from .models import Patient, Insurance, MedicalRecord

class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        # nos permite es crearuna lista de campos que queremos incluir en la serialización, en este caso, todos los campos del modelo Patient.
        fields = '__all__'

class InsuranceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Insurance
        fields = '__all__'

class MedicalRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalRecord
        fields = '__all__'


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        # nos permite es crearuna lista de campos que queremos incluir en la serialización, en este caso, todos los campos del modelo Patient.
        fields = '__all__'