from django.shortcuts import render, redirect, get_object_or_404
from .models import Lead
from .forms import LeadForm
import csv
from django.http import HttpResponse

# List + search
def lead_list(request):
    query = request.GET.get('q', '')
    leads = Lead.objects.all()
    if query:
        leads = leads.filter(name__icontains=query) | leads.filter(email__icontains=query)
    return render(request, "lead_list.html", {'leads': leads, 'query': query})

# create
def lead_create(request):
    form = LeadForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lead_list')
    return render(request, "lead_forms.html", {'form': form})

# update
def lead_update(request, pk):
    lead = get_object_or_404(Lead, pk=pk)
    form = LeadForm(request.POST or None, instance=lead)
    if form.is_valid():
        form.save()
        return redirect('lead_list')
    return render(request, "lead_forms.html", {'form': form})

# delete
def lead_delete(request, pk):
    lead = get_object_or_404(Lead, pk=pk)
    lead.delete()
    return redirect('lead_list')

# export csv
def export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="leads.csv"'
    writer = csv.writer(response)
    writer.writerow(['Name', 'Email', 'Phone', 'Budget', 'Source', 'Status', 'Note'])
    for lead in Lead.objects.all():
        writer.writerow([lead.name, lead.email, lead.phone, lead.budget, lead.source, lead.status, lead.note])
    return response
