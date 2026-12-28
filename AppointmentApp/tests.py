from datetime import date, datetime, timedelta, timezone as datetime_timezone
from unittest.mock import Mock, patch

from django.http import QueryDict
from django.test import TestCase

from .admin import DateAppointmentFilter, confirmed_appointment
from .models import Appointment


class DateAppointmentFilterTests(TestCase):
    def apply_filter(self, value):
        params = QueryDict("", mutable=True)
        params["appointment_date"] = value
        queryset = Mock()
        date_filter = DateAppointmentFilter(
            request=None,
            params=params,
            model=Appointment,
            model_admin=None,
        )
        date_filter.queryset(None, queryset)
        return queryset

    def test_today_uses_local_date(self):
        with patch(
            "AppointmentApp.admin.timezone.localdate",
            return_value=date(2026, 11, 30),
        ):
            queryset = self.apply_filter("today")

        queryset.filter.assert_called_once_with(
            appointment_date__date=date(2026, 11, 30)
        )

    def test_past_seven_days_excludes_future_appointments(self):
        now = datetime(2026, 11, 30, 12, tzinfo=datetime_timezone.utc)

        with patch("AppointmentApp.admin.timezone.now", return_value=now):
            queryset = self.apply_filter("past_7_days")

        queryset.filter.assert_called_once_with(
            appointment_date__range=(now - timedelta(days=7), now)
        )

    def test_this_month_is_limited_to_current_year(self):
        with patch(
            "AppointmentApp.admin.timezone.localdate",
            return_value=date(2026, 11, 30),
        ):
            queryset = self.apply_filter("this_month")

        queryset.filter.assert_called_once_with(
            appointment_date__year=2026,
            appointment_date__month=11,
        )

    def test_this_year_uses_local_year(self):
        with patch(
            "AppointmentApp.admin.timezone.localdate",
            return_value=date(2026, 11, 30),
        ):
            queryset = self.apply_filter("this_year")

        queryset.filter.assert_called_once_with(appointment_date__year=2026)


class ConfirmedAppointmentActionTests(TestCase):
    def test_action_sets_confirmed_status(self):
        queryset = Mock()

        confirmed_appointment(None, None, queryset)

        queryset.update.assert_called_once_with(
            status=Appointment.Status.CONFIRMED
        )


class AppointmentApiViewTests(TestCase):
    def test_appointments_endpoint_requires_authentication(self):
        response = self.client.get("/api/appointments/")

        self.assertIn(response.status_code, (401, 403))
