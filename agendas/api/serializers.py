from rest_framework import serializers
from .models import Pessoa, Agenda


class PessoaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pessoa
        fields = [
            "id",
            "nome",
            "email",
            "telefone",
            "data_nascimento",
            "criado_em",
            "atualizado_em",
        ]


class AgendaSerializer(serializers.ModelSerializer):
    participantes = PessoaSerializer(many=True, read_only=True)

    class Meta:
        model = Agenda
        fields = [
            "id",
            "titulo",
            "descricao",
            "data",
            "hora",
            "local",
            "participantes",
            "criado_em",
        ]


class AgendaCreateUpdateSerializer(serializers.ModelSerializer):
    # recebe apenas os IDs das pessoas
    participantes = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Pessoa.objects.all()
    )

    class Meta:
        model = Agenda
        fields = [
            "id",
            "titulo",
            "descricao",
            "data",
            "hora",
            "local",
            "participantes",
        ]