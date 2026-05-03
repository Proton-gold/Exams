
from django.contrib import admin
from django.urls import path, include

import product

urlpatterns = [
    path('admin/', admin.site.urls),
    path ('product',include('product.urls'))
]
