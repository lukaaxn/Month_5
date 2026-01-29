from django.db.models import Avg
from rest_framework.decorators import api_view
@api_view(['GET'])
def product_reviews_list_api_view(request):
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
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Product, Category, Review
from .serializers import ProductSerializer, ProductDetailSerializer, CategorySerializer, ReviewSerializer
@api_view(['GET'])
def category_list_api_view(request):
    categories = Category.objects.all()
    data = CategorySerializer(categories, many=True).data
    return Response(data=data)

@api_view(['GET'])
def category_detail_api_view(request, id):
    try:
        category = Category.objects.get(id=id)
    except Category.DoesNotExist:
        return Response(data={'error': 'category not found!'}, status=404)
    data = CategorySerializer(category).data
    return Response(data=data)

@api_view(['GET'])
def review_list_api_view(request):
    reviews = Review.objects.all()
    data = ReviewSerializer(reviews, many=True).data
    return Response(data=data)

@api_view(['GET'])
def review_detail_api_view(request, id):
    try:
        review = Review.objects.get(id=id)
    except Review.DoesNotExist:
        return Response(data={'error': 'review not found!'}, status=404)
    data = ReviewSerializer(review).data
    return Response(data=data)

@api_view(['GET'])
def product_detail_api_view(request, id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(data={'error': 'product not found!'})
    data = ProductDetailSerializer(product, many=False).data
    return Response(data=data)


@api_view(http_method_names=['GET'])
def product_list_api_view(request):
    product = Product.objects.all()
    
    data = ProductSerializer(instance=product, many=True).data

    return Response(
        status=status.HTTP_200_OK,
        data=data
    )