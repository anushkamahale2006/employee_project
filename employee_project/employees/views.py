from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Employee


# Create your views here.
class EmployeeListView(ListView):
    model = Employee
    template_name = "employee_list.html"
    context_object_name = "employees"

class EmployeeCreateView(CreateView):
    model = Employee
    template_name = "employee_form.html"
    fields = ['name', 'email', 'department', 'salary']
    success_url = reverse_lazy('employee_list')

class EmployeeUpdateView(UpdateView):
    model = Employee
    template_name = "employee_form.html"
    fields = ['name', 'email', 'department', 'salary']
    success_url = reverse_lazy('employee_list')

class EmployeeDeleteView(DeleteView):
    model = Employee
    template_name = "employee_delete.html"
    success_url = reverse_lazy('employee_list')
