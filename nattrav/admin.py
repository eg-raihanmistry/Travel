from django.contrib import admin
from .models import (
    Train, Bus, Flight, Taxi, Ship, Hotel,
    Package, Visa, Tour, Guide,
    TrainBooking, BusBooking, FlightBooking,
    ShipBooking, HotelBooking, PackageBooking,
    VisaBooking, TourBooking, GuideBooking, TaxiBooking
)

@admin.register(Train)
class TrainAdmin(admin.ModelAdmin):
    list_display = ("train_number", "train_name", "from_place", "to_place", "departure_time")
    search_fields = ("train_number", "train_name", "from_place", "to_place")
    list_filter = ("from_place", "to_place")


@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ("bus_code", "bus_name", "bus_type", "from_place", "to_place", "departure_time")
    search_fields = ("bus_code", "bus_name", "from_place", "to_place")
    list_filter = ("bus_type", "from_place", "to_place")


@admin.register(Flight)
class FlightAdmin(admin.ModelAdmin):
    list_display = ("flight_code", "flight_name", "from_place", "to_place", "departure_time")
    search_fields = ("flight_code", "flight_name", "from_place", "to_place")
    list_filter = ("from_place", "to_place")


@admin.register(Taxi)
class TaxiAdmin(admin.ModelAdmin):
    list_display = ("taxi_code", "name", "car_type", "from_place", "to_place", "price")
    search_fields = ("taxi_code", "name", "from_place", "to_place")
    list_filter = ("car_type",)


@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ("hotel_code", "name", "city", "price_per_night", "rating", "type")
    search_fields = ("hotel_code", "name", "city", "type")
    list_filter = ("city", "rating", "type")


@admin.register(Ship)
class ShipAdmin(admin.ModelAdmin):
    list_display = ("ship_code", "name", "from_place", "to_place", "departure_time")
    search_fields = ("ship_code", "name", "from_place", "to_place")
    list_filter = ("from_place", "to_place")


@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ("pkg_code", "name", "city", "country", "price")
    search_fields = ("pkg_code", "name", "city", "country")
    list_filter = ("country", "city")


@admin.register(Visa)
class VisaAdmin(admin.ModelAdmin):
    list_display = ("visa_code", "name", "country", "visa_type", "price")
    search_fields = ("visa_code", "country", "visa_type")
    list_filter = ("visa_type", "country")


@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    list_display = ("tour_code", "name", "location", "category", "price")
    search_fields = ("tour_code", "name", "location", "category")
    list_filter = ("category", "location")


@admin.register(Guide)
class GuideAdmin(admin.ModelAdmin):
    list_display = ("guide_code", "guide_name", "city", "language", "guide_type")
    search_fields = ("guide_code", "guide_name", "city", "language")
    list_filter = ("city", "guide_type")

class BookingBaseAdmin(admin.ModelAdmin):
    readonly_fields = ("booking_id", "created_at")
    list_filter = ("created_at",)
    search_fields = ("booking_id", "full_name", "phone")


@admin.register(TrainBooking)
class TrainBookingAdmin(BookingBaseAdmin):
    list_display = ("booking_id", "user", "train_name", "from_place", "to_place", "journey_date", "created_at")


@admin.register(BusBooking)
class BusBookingAdmin(BookingBaseAdmin):
    list_display = ("booking_id", "user", "bus_name", "from_place", "to_place", "journey_date", "created_at")


@admin.register(TaxiBooking)
class TaxiBookingAdmin(BookingBaseAdmin):
    list_display = ("booking_id", "user", "taxi_name", "pickup", "drop", "trip_date", "created_at")


@admin.register(FlightBooking)
class FlightBookingAdmin(BookingBaseAdmin):
    list_display = ("booking_id", "user", "flight_name", "from_place", "to_place", "journey_date", "created_at")


@admin.register(ShipBooking)
class ShipBookingAdmin(BookingBaseAdmin):
    list_display = ("booking_id", "user", "ship_name", "from_place", "to_place", "journey_date", "created_at")


@admin.register(HotelBooking)
class HotelBookingAdmin(BookingBaseAdmin):
    list_display = ("booking_id", "user", "hotel_name", "check_in", "check_out", "created_at")


@admin.register(PackageBooking)
class PackageBookingAdmin(BookingBaseAdmin):
    list_display = ("booking_id", "user", "package_name", "destination", "start_date", "created_at")


@admin.register(VisaBooking)
class VisaBookingAdmin(BookingBaseAdmin):
    list_display = ("booking_id", "user", "country", "visa_type", "start_date", "created_at")


@admin.register(TourBooking)
class TourBookingAdmin(BookingBaseAdmin):
    list_display = ("booking_id", "user", "tour_name", "city", "date", "created_at")


@admin.register(GuideBooking)
class GuideBookingAdmin(BookingBaseAdmin):
    list_display = ("booking_id", "user", "guide_name", "city", "date", "hours", "created_at")
