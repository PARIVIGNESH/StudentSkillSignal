from django.contrib import admin
from django.urls import path
from skillapp import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Leaderboard
    path('leaderboard/', views.leaderboard, name='leaderboard'),
]