from django.contrib import admin
from django.urls import path

from main.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('categories/', CategoriesAPIView.as_view()),
    path('products/', ProductListCreateAPIView.as_view()),
]
