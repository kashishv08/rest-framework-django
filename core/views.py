from rest_framework.views import APIView
from django.db.models import Count
from .serializers import CollectionSerializer
from .models import Collection
from django.shortcuts import get_object_or_404
from .serializers import ProductSerialize
from .models import Product
from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.mixins import ListModelMixin, CreateModelMixin, UpdateModelMixin, DestroyModelMixin, RetrieveModelMixin


# Create your views here.
class ProductList(ListModelMixin, CreateModelMixin, GenericAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerialize

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)
    
class GetProduct(RetrieveModelMixin,UpdateModelMixin, DestroyModelMixin , GenericAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerialize

    def put(self, request, pk):
        return self.update(request, pk)

    def delete(self, request, pk):
        return self.destroy(request,pk)

    def patch(self, request, pk):
        return self.partial_update(request, pk)

    def get(self, request, pk):
        return self.retrieve(request, pk)


class CollectionList(ListModelMixin,CreateModelMixin,GenericAPIView):
    queryset = Collection.objects.all()
    serializer_class = CollectionSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)

class GetCollection(RetrieveModelMixin,UpdateModelMixin, DestroyModelMixin , GenericAPIView):
    queryset = Collection.objects.all()
    serializer_class = CollectionSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request,  *args, **kwargs):
        return self.partial_update(request,  *args, **kwargs)

    def delete(self, request,  *args, **kwargs):
        return self.destroy(request,  *args, **kwargs)



# @api_view(['GET', 'POST'])
# def home(request):
#     if request.method == 'GET':
#         products = Product.objects.all()
#         serializer = ProductSerialize(products, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#     elif request.method == 'POST':
#         product_create = ProductSerialize(data=request.data)
#         if product_create.is_valid(raise_exception=True):
#             product_create.save()
#         return Response(product_create.data, status=status.HTTP_201_CREATED)


# @api_view(['DELETE', 'GET', 'PUT', 'PATCH'])
# def get_prod(request, id):
#     try:
#         if request.method == 'GET':
#             products = get_object_or_404(Product, id=id)
#             serializer = ProductSerialize(products)
#         elif request.method == 'DELETE':
#             instance = get_object_or_404(Product, id=id)
#             instance.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
#         elif request.method == 'PUT':
#             instance = Product.objects.get(id=id)
#             serializer = ProductSerialize(data=request.data, instance=instance)
#             if serializer.is_valid(raise_exception=True):
#                 serializer.save()
#             return Response(serializer.data)
#         elif request.method == 'PATCH':
#             instance = Product.objects.get(id=id)
#             serializer = ProductSerialize(data=request.data, instance=instance, partial=True)
#             if serializer.is_valid(raise_exception=True):
#                 serializer.save()
#             return Response(serializer.data)
#     except Product.DoesNotExist:
#         return Response(status=status.Http_404_NOT_FOUND)
#     return Response(serializer.data)

# @api_view(['GET', 'POST'])
# def collection(request):
#     if request.method == 'GET':
#         queryset = Collection.objects.all()
#         print("queryset==================================", queryset)
#         serializer = CollectionSerializer(queryset, many=True)
#     if request.method == 'POST':
#         serializer = CollectionSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#     return Response(serializer.data, status=status.HTTP_200_OK)


# @api_view(['GET', 'DELETE', 'PUT','PATCH'])
# def get_Collection(request,id):
#     collection = get_object_or_404(Collection, pk=id)
#     if request.method == 'GET':
#         collection = Collection.objects.annotate(total_products=Count("product")).get(pk=id)
#         serializer = CollectionSerializer(collection)
#         return Response(serializer.data)

#     elif request.method == 'DELETE':
#         collection.delete()
#         return Response(status=status.HTTP_200_OK)

#     elif request.method == 'PUT':
#         serializer = CollectionSerializer(data=request.data, instance=collection)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(status=status.HTTP_200_OK)

#     elif request.method == 'PATCH':
#         serializer = CollectionSerializer(data=request.data, instance=collection, partial=True)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(status=status.HTTP_200_OK)


