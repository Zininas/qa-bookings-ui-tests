from playwright.sync_api import Page, expect

from pages.booking_form import BookingForm
from pages.bookings_page import BookingsPage

def test_existing_is_found_by_guest_name(user_page: Page):

    bookings = BookingsPage(user_page)
    bookings.find_guest("Sara Katz")
    row = bookings.row_of("Sara Katz")
    expect(row).to_have_count(1)
    expect(row.get_by_test_id("booking-room")).to_have_text("15")


def test_new_booking_form_opens(user_page: Page):

    bookings = BookingsPage(user_page)
    bookings.open_new_booking()

    form = BookingForm(user_page)
    expect(form.dialog).to_be_visible()
    expect(form.name).to_be_visible()
    expect(form.email).to_be_visible()
    expect(form.room).to_be_visible()
    expect(form.guests).to_be_visible()
    expect(form.check_in).to_be_visible()
    expect(form.check_out).to_be_visible()
    expect(form.submit).to_be_visible()