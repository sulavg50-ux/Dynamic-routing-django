from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('testproj/', include('testproj.urls')),
    path('', include('testproj.urls')),
]
