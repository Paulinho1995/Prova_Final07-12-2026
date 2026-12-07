from django.db import models


class MetaEconomia(models.Model):
    nome = models.CharField(max_length=100)
    valor_alvo = models.DecimalField(max_digits=10, decimal_places=2)
    valor_guardado = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    data_limite = models.DateField()

    def __str__(self):
        return self.nome
