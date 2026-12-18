from django.test import TestCase
from django.urls import reverse

from .models import Employee


class EmployeeEditingTests(TestCase):
    def setUp(self):
        self.employee = Employee.objects.create(
            name='Asha',
            email='asha@example.com',
            department='Engineering',
            salary='75000.00',
        )

    def test_employee_list_renders_editable_text_fields(self):
        response = self.client.get(reverse('employee_list'))

        self.assertContains(response, 'contenteditable="true"', count=4)
        for field in ('name', 'email', 'department', 'salary'):
            self.assertContains(response, f'data-field="{field}"')
