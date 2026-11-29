from decimal import Decimal

from django.test import TestCase
from restaurant.models import Menu


class MenuTest(TestCase):

    def test_menu_string_representation(self):
        menu = Menu.objects.create(
            title="Greek Salad",
            price=Decimal("12.50"),
            inventory=20
        )

        self.assertEqual(str(menu), "Greek Salad")