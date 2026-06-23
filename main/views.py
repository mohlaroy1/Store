from django.core.paginator import Paginator
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import ListCreateAPIView
from rest_framework. pagination import PageNumberPagination, LimitOffsetPagination
from rest_framework.filters import SearchFilter

from .serializers import *
from .paginations import *

class CategoriesAPIView(APIView):
    def get(self, request):
        categories = Category.objects.all()

        query_search = request.query_params.get('q')
        if query_search:
            categories = categories.filter(name__icontains=query_search)

        paginator = PageNumberPagination()
        paginator.page_size = 2

        page = paginator.paginate_queryset(categories, request)

        serializer = CategorySerializer(page, many=True)
        return paginator.get_paginated_response(serializer.data)

    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {
                'message': 'Category successfully created!',
                'data': serializer.data
            },
            status = status.HTTP_201_CREATED
        )


class ProductListCreateAPIView(ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    #pagination_class = ProductPagination
    filter_backends = (SearchFilter,)
    search_fields = ('name', 'details')