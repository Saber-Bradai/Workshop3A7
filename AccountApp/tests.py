from datetime import date, timedelta

from django.test import TestCase
from django.utils import timezone

from AppointmentApp.models import Appointment
from .models import Doctor, Patient

class HomeViewTests(TestCase):
    def test_home_page_returns_welcome_message(self):
        response = self.client.get("/account/home/Ada/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Hello Ada")


class DoctorListViewTests(TestCase):
    def test_doctors_page_links_to_detail(self):
        doctor = Doctor.objects.create(
            username="ada-doctor",
            first_name="Ada",
            last_name="Lovelace",
            license_number="123456",
            phone="12345678",
        )

        response = self.client.get("/account/doctors/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ada Lovelace")
        self.assertContains(response, f'href="/account/doctors/{doctor.pk}/"')


class DoctorDetailViewTests(TestCase):
    def test_detail_page_lists_doctor_appointments(self):
        doctor = Doctor.objects.create(
            username="ada-doctor",
            first_name="Ada",
            last_name="Lovelace",
            license_number="123456",
            phone="12345678",
        )
        patient = Patient.objects.create(
            username="grace-patient",
            national_id="12345678",
            phone="87654321",
            birth_date=date(1990, 1, 1),
        )
        Appointment.objects.create(
            reason="Annual checkup",
            appointment_date=timezone.now() + timedelta(days=1),
            doctor=doctor,
            patient=patient,
        )

        response = self.client.get(f"/account/doctors/{doctor.pk}/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, f"Detail Doctor {doctor.pk}")
        self.assertContains(response, "Annual checkup")
