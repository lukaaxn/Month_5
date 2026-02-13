from django.db.models import Avg
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework import generics
from .models import Product, Category, Review
from .serializers import ProductSerializer, ProductDetailSerializer, CategorySerializer, ReviewSerializer

class ProductReviewsListAPIView(APIView):
    def get(self, request):
        products = Product.objects.all()
        result = []
        for product in products:
            reviews = product.reviews.all()
            avg_rating = reviews.aggregate(rating=Avg('stars'))['rating']
            result.append({
                'id': product.id,
                'title': product.title,
                'description': product.description,
                'price': str(product.price),
                'category': CategorySerializer(product.category).data if product.category else None,
                'reviews': ReviewSerializer(reviews, many=True).data,
                'rating': avg_rating
            })
        return Response(result)
class CategoryListAPIView(APIView):
    def get(self, request):
        categories = Category.objects.all()
        data = CategorySerializer(categories, many=True).data
        return Response(data=data)

    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

class CategoryDetailAPIView(APIView):
    def get_object(self, id):
        try:
            return Category.objects.get(id=id)
        except Category.DoesNotExist:
            return None

    def get(self, request, id):
        category = self.get_object(id)
        if not category:
            return Response({'error': 'category not found!'}, status=404)
        data = CategorySerializer(category).data
        return Response(data=data)

    def put(self, request, id):
        category = self.get_object(id)
        if not category:
            return Response({'error': 'category not found!'}, status=404)
        serializer = CategorySerializer(category, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, id):
        category = self.get_object(id)
        if not category:
            return Response({'error': 'category not found!'}, status=404)
        category.delete()
        return Response(status=204)

class ReviewListAPIView(APIView):
    def get(self, request):
        reviews = Review.objects.all()
        data = ReviewSerializer(reviews, many=True).data
        return Response(data=data)

    def post(self, request):
        serializer = ReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

class ReviewDetailAPIView(APIView):
    def get_object(self, id):
        try:
            return Review.objects.get(id=id)
        except Review.DoesNotExist:
            return None

    def get(self, request, id):
        review = self.get_object(id)
        if not review:
            return Response({'error': 'review not found!'}, status=404)
        data = ReviewSerializer(review).data
        return Response(data=data)

    def put(self, request, id):
        review = self.get_object(id)
        if not review:
            return Response({'error': 'review not found!'}, status=404)
        serializer = ReviewSerializer(review, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, id):
        review = self.get_object(id)
        if not review:
            return Response({'error': 'review not found!'}, status=404)
        review.delete()
        return Response(status=204)

class ProductDetailAPIView(APIView):
    def get_object(self, id):
        try:
            return Product.objects.get(id=id)
        except Product.DoesNotExist:
            return None

    def get(self, request, id):
        product = self.get_object(id)
        if not product:
            return Response({'error': 'product not found!'}, status=404)
        data = ProductDetailSerializer(product, many=False).data
        return Response(data=data)

    def put(self, request, id):
        product = self.get_object(id)
        if not product:
            return Response({'error': 'product not found!'}, status=404)
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, id):
        product = self.get_object(id)
        if not product:
            return Response({'error': 'product not found!'}, status=404)
        product.delete()
        return Response(status=204)


class ProductListAPIView(APIView):
    def get(self, request):
        product = Product.objects.all()
        data = ProductSerializer(instance=product, many=True).data
        return Response(status=status.HTTP_200_OK, data=data)

    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)