from rest_framework.decorators import api_view  # transforma uma função em view do DRF
from rest_framework.response import Response  # devolve o JSON com o status code
from rest_framework import status  # constantes de status code (200, 201, 400...)
from django.shortcuts import get_object_or_404
from .models import MetaEconomia
from .serializers import MetaEconomiaSerializer


@api_view(['GET', 'POST'])  # esta rota só aceita GET e POST
def metas_lista(request):
    if request.method == 'GET':  # lista todas as metas
        metas = MetaEconomia.objects.all()
        serializer = MetaEconomiaSerializer(metas, many=True)  # many=True: é uma lista de objetos
        return Response(serializer.data, status=status.HTTP_200_OK)

    # POST: cria uma nova meta
    serializer = MetaEconomiaSerializer(data=request.data)  # JSON recebido -> serializer
    if serializer.is_valid():  # roda as validações (inclui validate_valor_alvo)
        serializer.save()  # grava no banco
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)  # devolve os erros do serializer


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def metas_detalhe(request, pk):
    meta = get_object_or_404(MetaEconomia, pk=pk)

    if request.method == 'GET':
        serializer = MetaEconomiaSerializer(meta)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method in ('PUT', 'PATCH'):
        serializer = MetaEconomiaSerializer(
            meta,
            data=request.data,
            partial=request.method == 'PATCH',
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    meta.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
