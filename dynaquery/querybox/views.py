from django.shortcuts import render
from .models import SalesRecord, QueryStorage, PartitionBy
from rest_framework.views import APIView
import json
import requests
from datetime import datetime
from django.db.models import F, Window, Sum
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.db.models.functions import RowNumber, Rank, DenseRank
from rest_framework.response import Response
from .serializers import  QueryFormationSeriliazer, PartitionSerializer
from rest_framework import viewsets, mixins
import django.db.models.functions as db_functions
from rest_framework import status
from utils.window_functions import list_window_functions
import django.db.models as db_models


def get_queryset(data):
    print(data)
    partitionby = data["expression"]
    category = data["category"]
    orderby = data["orderby"]

    response = SalesRecord.objects.annotate(
        field = Window(
            expression=Sum("price"),
            partition_by=[F(category)],
            order_by=[F(orderby).desc()]
        )
    )   

    return response

class QueryViewSet(viewsets.ModelViewSet):
    
    queryset = QueryStorage.objects.all()
    serializer_class = QueryFormationSeriliazer

    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

class PartitionViewSet(viewsets.ModelViewSet):
    queryset = PartitionBy.objects.all()
    serializer_class = PartitionSerializer

    def create(self, request, *args, **kwargs):
        serialzer = PartitionSerializer(data=request.data)
        serialzer.is_valid(raise_exception=True)

        data = serialzer.validated_data
        response = get_queryset(data)

        return Response(list(response.values()))

class RecordViewSet(APIView):
    def post(self, request):
        data = request.data
        response = get_queryset(data)
        print(response)

        return Response(list(response.values()))

