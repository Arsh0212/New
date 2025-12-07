from rest_framework import serializers
from .models import SalesRecord, QueryStorage, PartitionBy

class QueryFormationSeriliazer(serializers.ModelSerializer):
    class Meta:
        model=QueryStorage
        fields = "__all__"


class PartitionSerializer(serializers.ModelSerializer):
    class Meta:
        model = PartitionBy
        fields = ["category","orderby","expression","field"]