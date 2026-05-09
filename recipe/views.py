from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from rest_framework import viewsets
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from core.models import Recipe
from recipe.serializers import RecipeSerializer


class RecipeViewSet(viewsets.ModelViewSet):

    serializer_class = RecipeSerializer

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAuthenticated]

    queryset = Recipe.objects.all()

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]

    filterset_fields = ['title']

    search_fields = ['title', 'description']

    ordering_fields = ['title', 'time_minutes', 'price']

    def get_queryset(self):

        return self.queryset.filter(
            user=self.request.user
        ).order_by('-id')

    def perform_create(self, serializer):

        serializer.save(user=self.request.user)