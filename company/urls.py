from django.contrib import admin
from django.urls import path
from assets.views import MaintenanceCreateView, AssetListView, export_assets_csv

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', AssetListView.as_view(), name='asset-list'),
    path('assets/', AssetListView.as_view(), name='asset-list'),
    path('asset/<int:pk>/maintain/', MaintenanceCreateView.as_view(), name='maintenance-create'),
    path('assets/export/csv/', export_assets_csv, name='export-assets-csv'),
]