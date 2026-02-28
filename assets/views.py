import csv

from django.http import HttpResponse
from django.views.generic import CreateView, ListView
from django.db.models import Sum
from django.urls import reverse
from .models import Asset, MaintenanceLog


class AssetListView(ListView):
    model = Asset
    template_name = 'asset_list.html'
    context_object_name = 'assets'
    paginate_by = 5

    def get_queryset(self):
        return (
            Asset.objects
            .select_related('assigned_to')
            .annotate(repair_total=Sum('maintenance_logs__cost'))
            .order_by('id')
        )
    
class MaintenanceCreateView(CreateView):
    model = MaintenanceLog
    fields = ['service_date', 'description', 'cost']
    template_name = 'assets/maintenance_form.html'

    def form_valid(self, form):
        asset = Asset.objects.get(pk=self.kwargs['pk'])
        form.instance.asset = asset
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['asset'] = Asset.objects.get(pk=self.kwargs['pk'])
        return context

    def get_success_url(self):
        return reverse('asset-list')


def export_assets_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="asset_report.csv"'

    writer = csv.writer(response)
    writer.writerow(['Asset Name', 'Type', 'Cost', 'Assigned User'])

    assets = Asset.objects.select_related('assigned_to').all().order_by('id')
    for asset in assets:
        writer.writerow([
            asset.name,
            asset.asset_type,
            asset.cost,
            asset.assigned_to.username,
        ])

    return response