from django.test import TestCase
from django.urls import reverse


class MonitorTests(TestCase):
    def test_index(self):
        response = self.client.get(reverse("index"))
        self.assertContains(response, "Мониторинг системы")
        self.assertContains(response, "monitor.js")

    def test_metrics(self):
        response = self.client.get(reverse("metrics"))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(0 <= data["cpu"] <= 100)
        self.assertTrue(0 <= data["memory"] <= 100)
        self.assertRegex(data["time"], r"^\d{2}:\d{2}:\d{2}$")
        self.assertEqual(response["Cache-Control"], "no-store")
