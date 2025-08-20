from django.views.generic import TemplateView, CreateView, ListView
from django.urls import reverse_lazy
from django.db.models import Avg
from .models import Flight
from .forms import FlightForm

class HomeView(TemplateView):
    template_name = 'flights/home.html'

class FlightCreateView(CreateView):
    model = Flight
    form_class = FlightForm
    template_name = 'flights/flight_form.html'
    success_url = reverse_lazy('flights:list')

class FlightListView(ListView):
    model = Flight
    context_object_name = 'flights'
    template_name = 'flights/flight_list.html'
    ordering = ['price'] 

class FlightStatsView(TemplateView):
    template_name = 'flights/flight_stats.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        total_national  = Flight.objects.filter(type=Flight.NATIONAL).count()
        total_international  = Flight.objects.filter(type=Flight.INTERNATIONAL).count()
        avg_national    = (Flight.objects.filter(type=Flight.NATIONAL).aggregate(avg=Avg('price'))['avg'])
        context.update({
            'total_nat': total_national,
            'total_int': total_international,
            'avg_nat': avg_national,
        })
        return context
