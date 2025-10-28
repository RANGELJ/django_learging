from rest_framework import viewsets
from .models import Club
from .serializers import ClubSerializer

# Create your views here.
class ClubViewSet(viewsets.ModelViewSet):
    queryset = Club.objects.all()[:10]
    serializer_class = ClubSerializer
