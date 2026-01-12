from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from collections import Counter
from .models import Field, Crop


@login_required
def dashboard(request):
    fields = Field.objects.filter(farmer=request.user)
    crops = Crop.objects.filter(farmer=request.user)

    # ✅ Prepare data for "Farm Data Distribution" chart
    # Count number of crops per field
    field_crop_counter = Counter(
        crops.values_list('field__field_name', flat=True)
    )

    field_crop_labels = list(field_crop_counter.keys())
    field_crop_values = list(field_crop_counter.values())

    return render(request, 'data_management/dashboard.html', {
        'fields': fields,
        'crops': crops,
        'field_crop_labels': field_crop_labels,
        'field_crop_values': field_crop_values,
    })


@login_required
def add_field(request):
    if request.method == 'POST':
        Field.objects.create(
            farmer=request.user,
            field_name=request.POST['field_name'],
            location=request.POST['location'],
            area_acres=request.POST['area'],
            soil_type=request.POST['soil']
        )
        return redirect('data_dashboard')

    return render(request, 'data_management/add_field.html')


@login_required
def add_crop(request):
    fields = Field.objects.filter(farmer=request.user)

    if request.method == 'POST':
        Crop.objects.create(
            farmer=request.user,
            field_id=request.POST['field'],
            crop_name=request.POST['crop_name'],
            season=request.POST['season'],
            sowing_date=request.POST['sowing_date'],
        )
        return redirect('data_dashboard')

    return render(request, 'data_management/add_crop.html', {'fields': fields})
