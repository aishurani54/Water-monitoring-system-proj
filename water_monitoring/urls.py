from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from monitoring import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.user_login, name='login'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('water-quality/', views.water_quality, name='water_quality'),
    path('water-image/', views.water_image, name='water_image'),
]
urlpatterns += static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)