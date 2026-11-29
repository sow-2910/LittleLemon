from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from rest_framework import status

from restaurant.models import Menu
from restaurant.serializers import MenuSerializer


class MenuViewTest(TestCase):

    def setUp(self):
        self.menu1 = Menu.objects.create(
            title="Greek Salad",
            price=Decimal("12.50"),
            inventory=20
        )

        self.menu2 = Menu.objects.create(
            title="Grilled Fish",
            price=Decimal("18.99"),
            inventory=15
        )

        # Authenticate the test client if authentication
        # is required by the project's API settings.
        user = get_user_model().objects.create_user(
            username="menu_test_user"
        )
        self.client.force_login(user)

    def test_getall(self):
        url = reverse("menu-items")

        response = self.client.get(url)

        menus = Menu.objects.all()
        serializer = MenuSerializer(menus, many=True)

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            response.json(),
            serializer.data
        )