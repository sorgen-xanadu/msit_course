from django.urls import path
from .views import (
    DashboardView, 
    AssetListView, 
    AssetCreateView,
    SignUpView,
    AssetUpdateView,
    AssetDeleteView,
    AssetHistoryView, 
    AssetRevertView,
    MaintenanceRecordView,
)
from assets import views

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),
    path('list/', AssetListView.as_view(), name='asset-list'),
    path('create/', AssetCreateView.as_view(), name='asset-create'),
    path('update/<int:pk>/', AssetUpdateView.as_view(), name='asset-update'),
    path('delete/<int:pk>/', AssetDeleteView.as_view(), name='asset-delete'),
    path('register/', SignUpView.as_view(), name='register'),
    path('<int:pk>/history/', AssetHistoryView.as_view(), name='asset-history'),
    path('<int:pk>/history/<int:history_id>/revert/', AssetRevertView.as_view(), name='asset-revert'),
    path('<int:asset_pk>/maintenance/', MaintenanceRecordView.as_view(), name='maintenance-records'),
    path('export-assets/', views.export_assets_csv, name='export-assets'),
]