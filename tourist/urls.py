from django.urls import path
from . import views

urlpatterns = [
    path('', views.destination_list, name='destination_list'),
    path('destination/<int:pk>/', views.destination_detail, name='destination_detail'),
    path('create/', views.create_destination, name='destination_create'),
    path('update/<int:pk>/', views.destination_update, name='destination_update'),
    path('destination/<int:id>/delete/', views.delete, name='destination_delete'),

    # API endpoints
    path('api/destinations/', views.TouristDestinationListCreateView.as_view(), name='api_destination_list'),
    path('api/destinations/<int:pk>/', views.TouristDestinationDetailView.as_view(), name='api_destination_detail'),
path('destination/<int:destination_id>/add-image/', views.add_destination_image, name='add_destination_image'),
path('delete-api/<int:pk>/',views.TouristDeleteView.as_view(),name='delete'),

]