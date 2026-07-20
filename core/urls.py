from .views import views
from django.urls import path

urlpatterns = [
    path('products/', views.home),
    path('products/<int:id>', views.get_prod),
    path('collections/', views.collection),
    path('collections/<int:id>', views.get_Collection)
]
