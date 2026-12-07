from decimal import Decimal

from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status

from .models import MetaEconomia


class MetaEconomiaApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_lista_e_cria_meta(self):
        response = self.client.post(
            '/api/metas/',
            {
                'nome': 'Reserva',
                'valor_alvo': '1000.00',
                'valor_guardado': '100.00',
                'data_limite': '2026-12-31',
            },
            format='json',
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(MetaEconomia.objects.count(), 1)
        self.assertEqual(MetaEconomia.objects.get().valor_guardado, Decimal('100.00'))

    def test_rejeita_valor_alvo_zero(self):
        response = self.client.post(
            '/api/metas/',
            {
                'nome': 'Reserva',
                'valor_alvo': '0.00',
                'data_limite': '2026-12-31',
            },
            format='json',
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('valor_alvo', response.data)

    def test_rejeita_valor_guardado_negativo(self):
        response = self.client.post(
            '/api/metas/',
            {
                'nome': 'Reserva',
                'valor_alvo': '1000.00',
                'valor_guardado': '-1.00',
                'data_limite': '2026-12-31',
            },
            format='json',
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('valor_guardado', response.data)

    def test_busca_atualiza_e_remove_meta(self):
        meta = MetaEconomia.objects.create(
            nome='Viagem',
            valor_alvo=Decimal('5000.00'),
            valor_guardado=Decimal('500.00'),
            data_limite='2026-12-31',
        )

        response = self.client.patch(
            f'/api/metas/{meta.pk}/',
            {'valor_guardado': '750.00'},
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        meta.refresh_from_db()
        self.assertEqual(meta.valor_guardado, Decimal('750.00'))

        response = self.client.delete(f'/api/metas/{meta.pk}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(MetaEconomia.objects.filter(pk=meta.pk).exists())
