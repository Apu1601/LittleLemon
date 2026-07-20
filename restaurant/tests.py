from django.test import TestCase
from .models import Menu

class MenuModelTest(TestCase):

    def test_menu_creation(self):
        item = Menu.objects.create(
            title="Pizza",
            price=9.99,
            inventory=10
        )

        self.assertEqual(item.title, "Pizza")
        self.assertEqual(item.inventory, 10)
