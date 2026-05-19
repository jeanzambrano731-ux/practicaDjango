from django.contrib import admin
from django.urls import path, include

urlpatterns = [

    path('secure-operations-panel/', admin.site.urls),

    path('accounts/', include('django.contrib.auth.urls')),

    path('', include('incidents.urls')),
]
