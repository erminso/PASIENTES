from .serializers import PatientSerializer, InsuranceSerializer, MedicalRecordSerializer
from .models import Patient, Insurance, MedicalRecord

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.generics import (
    ListAPIView,
    CreateAPIView,
    RetrieveUpdateDestroyAPIView,
)

# GET: /api/patients/list => "LISTAR" Devuelve una lista de todos los pacientes registrados en el sistema.
# POST: /api/patients/list => "CREAR" Permite crear un nuevo paciente en el sistema.
# GET: /api/patients/{pk} => "DETALLES" Devuelve los detalles de un paciente específico, incluyendo su información personal, historial médico y seguros asociados.
# PUT: /api/patients/{pk} => "ACTUALIZAR" Permite actualizar la información de un paciente específico, como su información personal, historial médico o seguros asociados.
# DELETE: /api/patients/{pk} => "ELIMINAR" Permite eliminar un paciente específico del sistema.


class ListPatientsView(ListAPIView, CreateAPIView):
    allowed_methods = ["GET", "POST"]
    serializer_class = PatientSerializer
    queryset = Patient.objects.all()


class DetailPatientView(RetrieveUpdateDestroyAPIView):
    allowed_methods = ["GET", "PUT", "DELETE"]
    serializer_class = PatientSerializer
    queryset = Patient.objects.all()
