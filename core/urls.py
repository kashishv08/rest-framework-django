from . import views
from django.urls import path

urlpatterns = [
    path('products/', views.ProductList.as_view()),
    path('products/<int:id>', views.GetProduct.as_view()),
    path('collections/', views.CollectionList.as_view()),
    path('collections/<int:id>', views.GetCollection.as_view())
]
