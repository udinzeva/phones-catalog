from datetime import date
from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from phones.models import Phone


class PhoneTestCase(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.phone = Phone.objects.create(
            id=1,
            name='Samsung Galaxy S24',
            price=Decimal('50000.00'),
            image='phone.jpg',
            release_date=date(2024, 1, 17),
            lte_exists=True
        )

    def test_phone_creation(self):
        self.assertEqual(Phone.objects.count(), 1)
        self.assertEqual(self.phone.slug, 'samsung-galaxy-s24')

    def test_catalog_status(self):
        response = self.client.get(reverse('catalog'))
        self.assertEqual(response.status_code, 200)

    def test_phone_in_catalog(self):
        response = self.client.get(reverse('catalog'))
        self.assertContains(response, self.phone.name)
