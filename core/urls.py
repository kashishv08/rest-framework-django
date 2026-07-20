from rest_framework.routers import DefaultRouter
from . import views
from django.urls import path
from rest_framework.routers import SimpleRouter

router = DefaultRouter()

router.register("collections", views.CollectionModelView)
router.register("products", views.ProductModelView)


urlpatterns = router.urls
