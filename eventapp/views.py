from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from .models import Event, Registration
from .forms import RegistrationForm

def event_list(request):
    events = Event.objects.all()
    return render(request, 'eventapp/event_list.html', {'events': events})

def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)
    return render(request, 'eventapp/event_detail.html', {'event': event})

def register(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            reg = form.save(commit=False)
            reg.event = event
            reg.save()
            return render(request, 'eventapp/success.html', {'event': event, 'registration': reg})
    else:
        form = RegistrationForm()
    return render(request, 'eventapp/register.html', {'event': event, 'form': form})

# simple API endpoints (optional)
def events_api(request):
    events = Event.objects.all().values('id','title','description','date','location')
    return JsonResponse({'events': list(events)})

def register_api(request):
    return JsonResponse({'message': 'Registration API placeholder'})
