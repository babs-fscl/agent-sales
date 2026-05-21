from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_home, name='dashboard_home'),
    path('agent/<uuid:connection_id>/', views.dashboard_agent, name='dashboard_agent'),
    path('api/agent/<uuid:connection_id>/', views.query_agent, name='query_agent'),
]
