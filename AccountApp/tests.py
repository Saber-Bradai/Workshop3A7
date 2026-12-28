from datetime import date, timedelta

from django.test import TestCase
from django.utils import timezone

from AppointmentApp.models import Appointment
from .models import Doctor, Patient, User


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
        user = User.objects.create_user(
            username="detail-user",
            password="SecurePass!234",
        )
        self.client.force_login(user)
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


class PatientAppointmentsViewTests(TestCase):
    def test_patient_appointments_page_shows_appointments(self):
        user = User.objects.create_user(
            username="appointments-user",
            password="SecurePass!234",
        )
        self.client.force_login(user)
        doctor = Doctor.objects.create(
            username="ada-doctor",
            first_name="Ada",
            last_name="Lovelace",
            license_number="123456",
            phone="12345678",
        )
        patient = Patient.objects.create(
            username="grace-patient",
            first_name="Grace",
            last_name="Hopper",
            national_id="12345678",
            phone="87654321",
            birth_date=date(1990, 1, 1),
        )
        appointment = Appointment.objects.create(
            reason="Annual checkup",
            appointment_date=timezone.now() + timedelta(days=1),
            doctor=doctor,
            patient=patient,
        )

        response = self.client.get(
            f"/account/patients/{patient.pk}/rendezvous/"
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Rendez-vous de Grace Hopper")
        self.assertContains(response, "Annual checkup")
        self.assertContains(response, "30 min")
        self.assertContains(response, appointment.get_status_display())
        self.assertContains(
            response,
            f'href="/account/patients/{appointment.pk}/rendezvous/update/"',
        )


class PatientAppointmentUpdateViewTests(TestCase):
    def test_update_form_saves_and_returns_to_patient_appointments(self):
        user = User.objects.create_user(
            username="update-user",
            password="SecurePass!234",
        )
        self.client.force_login(user)
        doctor = Doctor.objects.create(
            username="ada-doctor",
            first_name="Ada",
            last_name="Lovelace",
            license_number="123456",
            phone="12345678",
        )
        patient = Patient.objects.create(
            username="grace-patient",
            first_name="Grace",
            last_name="Hopper",
            national_id="12345678",
            phone="87654321",
            birth_date=date(1990, 1, 1),
        )
        appointment = Appointment.objects.create(
            reason="Annual checkup",
            appointment_date=timezone.now() + timedelta(days=1),
            doctor=doctor,
            patient=patient,
        )

        response = self.client.get(
            f"/account/patients/{appointment.pk}/rendezvous/update/"
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enregistrer")
        self.assertContains(
            response,
            f'href="/account/patients/{patient.pk}/rendezvous/"',
        )

        original_appointment_date = appointment.appointment_date
        new_appointment_date = timezone.now() + timedelta(days=2)
        response = self.client.post(
            f"/account/patients/{appointment.pk}/rendezvous/update/",
            {
                "appointment_date": new_appointment_date.strftime(
                    "%Y-%m-%dT%H:%M"
                ),
                "reason": "Follow-up consultation",
            },
        )

        appointment.refresh_from_db()
        self.assertEqual(appointment.reason, "Follow-up consultation")
        self.assertNotEqual(appointment.appointment_date, original_appointment_date)
        self.assertEqual(appointment.status, Appointment.Status.PENDING)
        self.assertRedirects(
            response,
            f"/account/patients/{patient.pk}/rendezvous/",
        )


class AuthenticationViewTests(TestCase):
    def test_login_redirects_to_patient_list(self):
        User.objects.create_user(username="login-user", password="SecurePass!234")

        response = self.client.post(
            "/account/login/",
            {"username": "login-user", "password": "SecurePass!234"},
        )

        self.assertRedirects(response, "/account/patients/")

    def test_logout_uses_post_and_redirects_to_login(self):
        user = User.objects.create_user(
            username="login-user",
            password="SecurePass!234",
        )
        self.client.force_login(user)

        response = self.client.post("/account/logout/")

        self.assertRedirects(response, "/account/login/")
        self.assertNotIn("_auth_user_id", self.client.session)


class SpecialityApiViewTests(TestCase):
    def test_specialities_endpoint_requires_authentication(self):
        response = self.client.get("/api/specialities/")

        self.assertIn(response.status_code, (401, 403))
