from rest_framework import serializers  # ferramentas de serializer do DRF (objeto Python <-> JSON)
from .models import MetaEconomia  # model do próprio app


class MetaEconomiaSerializer(serializers.ModelSerializer):  # ModelSerializer monta os campos a partir do model
    class Meta:
        model = MetaEconomia  # de qual model vêm os dados
        fields = '__all__'  # todos os campos do model

    def validate_valor_alvo(self, valor_alvo):  # o DRF chama este método sozinho para validar o campo valor_alvo
        if valor_alvo <= 0:  # regra: precisa ser maior que zero
            raise serializers.ValidationError('O valor alvo precisa ser maior que zero.')  # is_valid() vira False -> 400
        return valor_alvo  # passou na regra

    def validate_valor_guardado(self, valor_guardado):
        if valor_guardado < 0:
            raise serializers.ValidationError('O valor guardado nao pode ser negativo.')
        return valor_guardado
