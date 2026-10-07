from pkgutil import resolve_name
from urllib import response

from django.test import TestCase
from .forms import UsernameForm
from .models import Visitor

# Create your tests here.



class UsernameFormTests(TestCase):
    def test_admin_is_rejected(self):
        form = UsernameForm(data={"username": "ADMIN"})
        self.assertFalse(form.is_valid())

    def test_13_characters_is_rejected(self):
        form = UsernameForm(data={"username": "a" * 13})
        self.assertFalse(form.is_valid())
        self.assertIn("username", form.errors)

    def test_12_characters_is_accepted(self):
        form = UsernameForm(data={"username": "a" * 12})
        self.assertTrue(form.is_valid())
        self.assertNotIn("username", form.errors)
    
    def test_username_is_required(self):
        form = UsernameForm(data={"username": ""})
        self.assertFalse(form.is_valid())
        self.assertIn("username", form.errors)


class VisitorViewTests(TestCase):
    def test_valid_post_creates_visitor(self):
        response = self.client.post("/", {"username": "Taras"})
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Visitor.objects.filter(name="Taras").exists())
        self.assertRedirects(response, "/")

    def test_invalid_post_does_not_create_visitor(self):
        response = self.client.post("/", {"username": "ADMIN"})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Visitor.objects.filter(name="ADMIN").exists())

    def test_visitor_creation_and_detail_view(self):
        visitor = Visitor.objects.create(name="Visitor")
        response = self.client.get(f"/visitors/{visitor.id}/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, visitor.name)

    def test_visitor_detail_view_with_invalid_id(self):
        response = self.client.get("/visitors/9999999999/")
        self.assertEqual(response.status_code, 404)



class GreetViewTests(TestCase):
    def test_greet_with_valid_name_and_age(self):
        response = self.client.get("/greet/Taras/?age=20")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Hello, Taras! You are 20 years old.")

    def test_greet_with_valid_name_and_age_and_name_query(self):
        response = self.client.get("/greet/Taras/?age=20&name=Other")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Hello, Taras! You are 20 years old.")
