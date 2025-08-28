from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('myapp.urls')),
    path('feedback/', include('feedback.urls')),
    path('', include('App.urls')),
]
