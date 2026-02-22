from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Library API endpoints
    path('api/', include('myapp.urls')),  # <-- აქ დავამატეთ შენი აპის სახელი
]