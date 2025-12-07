from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RecordViewSet, QueryViewSet, PartitionViewSet
router = DefaultRouter()

router.register(r"query",QueryViewSet)
router.register(r"partition",PartitionViewSet)

urlpatterns = [
    path('api/',include(router.urls)),
    path('api/trial',RecordViewSet.as_view())
]