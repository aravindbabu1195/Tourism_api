from django.shortcuts import render, redirect, get_object_or_404
from .models import TouristDestination, DestinationImage
from .forms import TouristDestinationForm, DestinationImageForm
from .serializers import TouristDestinationSerializer
from rest_framework import generics
from django.shortcuts import render, redirect
from .forms import TouristDestinationForm
from .models import TouristDestination
from django.shortcuts import render, get_object_or_404, redirect
from .models import TouristDestination, DestinationImage
from .forms import DestinationImageForm
import requests
# API Views
class TouristDestinationListCreateView(generics.ListCreateAPIView):
    queryset = TouristDestination.objects.all()
    serializer_class = TouristDestinationSerializer

class TouristDestinationDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = TouristDestination.objects.all()
    serializer_class = TouristDestinationSerializer

class TouristDeleteView(generics.DestroyAPIView):
    queryset = TouristDestination.objects.all()
    serializer_class = TouristDestinationSerializer


def create_destination(request):
    if request.method == 'POST':
        destination_form = TouristDestinationForm(request.POST)
        image_form = DestinationImageForm(request.POST, request.FILES)
        if destination_form.is_valid() and image_form.is_valid():
            destination = destination_form.save()
            image = image_form.save(commit=False)
            image.destination = destination
            image.save()
            return redirect('destination_list')
    else:
        destination_form = TouristDestinationForm()
        image_form = DestinationImageForm()

    return render(request, 'create.html', {
        'form': destination_form,
        'image_form': image_form
    })

def destination_update(request, pk):
    destination = get_object_or_404(TouristDestination, pk=pk)
    if request.method == 'POST':
        form = TouristDestinationForm(request.POST, instance=destination)
        files = request.FILES.getlist('images')
        if form.is_valid():
            form.save()
            for f in files:
                DestinationImage.objects.create(destination=destination, image=f)
            return redirect('destination_detail', pk=pk)
    else:
        form = TouristDestinationForm(instance=destination)
    return render(request, 'create.html', {'form': form, 'destination': destination})

from django.views.decorators.http import require_POST
from django.shortcuts import get_object_or_404, redirect
from .models import TouristDestination

@require_POST
def delete(request, id):
    destination = get_object_or_404(TouristDestination, pk=id)
    destination.delete()
    return redirect('destination_list')  # or wherever you want to land after deletion

# Template Views
def destination_list(request):
    destinations = TouristDestination.objects.prefetch_related('images').all()
    return render(request, 'list.html', {'destinations': destinations})

def destination_detail(request, pk):
    destination = get_object_or_404(TouristDestination, pk=pk)
    images = destination.images.all()
    return render(request, 'details.html', {'destination': destination, 'images': images})


def add_destination_image(request, destination_id):
    destination = get_object_or_404(TouristDestination, pk=destination_id)

    if request.method == 'POST':
        form = DestinationImageForm(request.POST, request.FILES)
        if form.is_valid():
            image = form.save(commit=False)
            image.destination = destination
            image.save()
            return redirect('destination_detail', pk=destination.pk)
    else:
        form = DestinationImageForm()

    return render(request, 'add_image.html', {
        'form': form,
        'destination': destination
    })