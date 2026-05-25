from django.shortcuts import render


from rest_framework import generics

from .models import Pessoa, Agenda
from .serializers import (
    PessoaSerializer,
    AgendaSerializer,
    AgendaCreateUpdateSerializer,
)


# =========================
# PESSOAS
# =========================

class PessoaListCreateView(generics.ListCreateAPIView):
    queryset = Pessoa.objects.all()
    serializer_class = PessoaSerializer


class PessoaDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Pessoa.objects.all()
    serializer_class = PessoaSerializer


# =========================
# AGENDAS
# =========================

class AgendaListCreateView(generics.ListCreateAPIView):
    queryset = Agenda.objects.all()

    def get_serializer_class(self):
        if self.request.method == "GET":
            return AgendaSerializer
        return AgendaCreateUpdateSerializer


class AgendaDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Agenda.objects.all()

    def get_serializer_class(self):
        if self.request.method == "GET":
            return AgendaSerializer
        return AgendaCreateUpdateSerializer