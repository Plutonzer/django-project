from pkgutil import resolve_name

from django.test import TestCase
from .forms import UsernameForm
from .models import Visitor

# Create your tests here.



class UsernameFormTests(TestCase):
    def test_admin_is_rejected(self):
        form = UsernameForm(data={"username": "ADMIN"})
        self.assertFalse(form.is_valid())


class VisitorViewTests(TestCase):
    def test_valid_post_creates_visitor(self):
        response = self.client.post("/", {"username": "Taras"})
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Visitor.objects.filter(name="Taras").exists())

    def test_invalid_post_does_not_create_visitor(self):
        response = self.client.post("/", {"username": "ADMIN"})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Visitor.objects.filter(name="ADMIN").exists())

