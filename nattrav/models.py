from django.conf import settings
from django.db import models
from django.contrib.auth.models import User
import uuid

def generate_unique_id(prefix: str) -> str:
    return prefix + uuid.uuid4().hex[:8].upper()

def generate_flight_id() -> str:
    return uuid.uuid4().hex[:10].upper()

class Booking(models.Model):
    BOOKING_TYPES = [
        ('train', 'Train'),
        ('bus', 'Bus'),
        ('flight', 'Flight'),
        ('hotel', 'Hotel'),
        ('taxi', 'Taxi'),
        ('ship', 'Ship'),
        ('package', 'Package'),
        ('visa', 'Visa'),
        ('tour', 'Tour'),
        ('guide', 'Guide'),
    ]

    STATUS_CHOICES = [
        ('upcoming', 'Upcoming'),
        ('today', 'Today'),
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    booking_type = models.CharField(max_length=20, choices=BOOKING_TYPES)
    title = models.CharField(max_length=200)

    from_place = models.CharField(max_length=100)
    to_place = models.CharField(max_length=100)
    journey_date = models.DateField()

    class_type = models.CharField(max_length=50, blank=True)
    quota = models.CharField(max_length=50, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='upcoming'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.user})"

class Train(models.Model):
    train_number = models.CharField(max_length=20, unique=True)
    train_name = models.CharField(max_length=100)
    from_place = models.CharField(max_length=100)
    to_place = models.CharField(max_length=100)
    departure_time = models.CharField(max_length=50)
    arrival_time = models.CharField(max_length=50)
    seats_available = models.IntegerField()

    def __str__(self):
        return f"{self.train_number} - {self.train_name}"


class Bus(models.Model):
    bus_code = models.CharField(max_length=20, unique=True)
    bus_name = models.CharField(max_length=150)
    from_place = models.CharField(max_length=100)
    to_place = models.CharField(max_length=100)
    departure_time = models.CharField(max_length=50)
    bus_type = models.CharField(max_length=50)
    seats_available = models.IntegerField()

    def __str__(self):
        return f"{self.bus_name} ({self.bus_code})"


class Flight(models.Model):
    flight_code = models.CharField(max_length=20, unique=True)
    flight_name = models.CharField(max_length=150)
    from_place = models.CharField(max_length=100)
    to_place = models.CharField(max_length=100)
    departure_time = models.CharField(max_length=20)
    seats_available = models.IntegerField()
    flight_class = models.CharField(max_length=50, default="Economy")

    def __str__(self):
        return f"{self.flight_name} ({self.flight_code})"


class Taxi(models.Model):
    taxi_code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=255)
    from_place = models.CharField(max_length=100)
    to_place = models.CharField(max_length=100)
    trip_type = models.CharField(max_length=50)
    car_type = models.CharField(max_length=50)
    price = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.name} ({self.taxi_code})"


class Ship(models.Model):
    ship_code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=255)
    from_place = models.CharField(max_length=100)
    to_place = models.CharField(max_length=100)
    cabin_type = models.CharField(max_length=50)
    departure_time = models.CharField(max_length=10)
    price = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.name} ({self.ship_code})"


class Hotel(models.Model):
    hotel_code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    price_per_night = models.IntegerField()
    rating = models.IntegerField()
    type = models.CharField(max_length=50)
    image = models.ImageField(upload_to="hotels/", blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.hotel_code})"


class Package(models.Model):
    pkg_code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    days = models.IntegerField()
    type = models.CharField(max_length=50)
    price = models.IntegerField()
    image = models.ImageField(upload_to="packages/", blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.pkg_code})"


class Visa(models.Model):
    visa_code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=255)
    country = models.CharField(max_length=100)
    region = models.CharField(max_length=50)
    visa_type = models.CharField(max_length=50)
    price = models.IntegerField()
    summary = models.TextField()
    features = models.TextField()  # comma-separated list
    image = models.ImageField(upload_to="visa/", blank=True, null=True)

    def features_list(self):
        return self.features.split(",")

    def __str__(self):
        return f"{self.name} ({self.visa_code})"


class Tour(models.Model):
    tour_code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    price = models.IntegerField()
    summary = models.TextField()
    features = models.TextField()
    image = models.ImageField(upload_to="tours/", blank=True, null=True)

    def features_list(self):
        return self.features.split(",")

    def __str__(self):
        return f"{self.name} ({self.tour_code})"


class Guide(models.Model):
    guide_code = models.CharField(max_length=10, unique=True)
    guide_name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    language = models.CharField(max_length=100)
    guide_type = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.guide_name} ({self.guide_code})"

class TrainBooking(models.Model):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    booking_id = models.CharField(max_length=14, unique=True, editable=False)

    train = models.ForeignKey(Train, null=True, blank=True, on_delete=models.SET_NULL)

    train_name = models.CharField(max_length=100)
    from_place = models.CharField(max_length=100)
    to_place = models.CharField(max_length=100)
    departure_time = models.CharField(max_length=50)

    journey_date = models.DateField()
    travellers = models.PositiveIntegerField(default=1)
    class_type = models.CharField(max_length=50, default="General")

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.booking_id:
            self.booking_id = generate_unique_id("TR")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.booking_id} - {self.train_name}"


class BusBooking(models.Model):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    booking_id = models.CharField(max_length=14, unique=True, editable=False)

    bus = models.ForeignKey(Bus, null=True, blank=True, on_delete=models.SET_NULL)

    bus_code = models.CharField(max_length=20)
    bus_name = models.CharField(max_length=150)
    bus_type = models.CharField(max_length=50)

    from_place = models.CharField(max_length=100)
    to_place = models.CharField(max_length=100)
    departure_time = models.CharField(max_length=50)

    passengers = models.PositiveIntegerField(default=1)
    journey_date = models.DateField()
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.booking_id:
            self.booking_id = generate_unique_id("BS")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.booking_id} - {self.bus_name}"


class FlightBooking(models.Model):
    booking_id = models.CharField(
        max_length=20,
        primary_key=True,
        default=generate_flight_id,
        editable=False
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    flight = models.ForeignKey(Flight, null=True, blank=True, on_delete=models.SET_NULL)

    flight_code = models.CharField(max_length=20)
    flight_name = models.CharField(max_length=150)
    from_place = models.CharField(max_length=100)
    to_place = models.CharField(max_length=100)
    time = models.CharField(max_length=20)
    flight_class = models.CharField(max_length=50)

    passengers = models.IntegerField(default=1)
    journey_date = models.DateField()
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.flight_name} ({self.booking_id})"


class ShipBooking(models.Model):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    booking_id = models.CharField(max_length=14, unique=True, editable=False)

    ship_code = models.CharField(max_length=20)
    ship_name = models.CharField(max_length=150)

    from_place = models.CharField(max_length=100)
    to_place = models.CharField(max_length=100)

    journey_date = models.DateField()
    time = models.CharField(max_length=20)

    cabin_type = models.CharField(max_length=50)
    passengers = models.IntegerField(default=1)

    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.booking_id:
            self.booking_id = generate_unique_id("SP")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.ship_name


class HotelBooking(models.Model):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    booking_id = models.CharField(max_length=12, unique=True, editable=False)

    hotel = models.ForeignKey(Hotel, null=True, blank=True, on_delete=models.SET_NULL)

    hotel_code = models.CharField(max_length=20, blank=True)
    hotel_name = models.CharField(max_length=100, blank=True)

    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    check_in = models.DateField()
    check_out = models.DateField()
    guests = models.PositiveIntegerField(default=1)
    rooms = models.PositiveIntegerField(default=1)
    special_requests = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.booking_id:
            self.booking_id = generate_unique_id("HT")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.booking_id} - {self.hotel_name}"


class PackageBooking(models.Model):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    booking_id = models.CharField(max_length=14, unique=True, editable=False)

    package_code = models.CharField(max_length=10)
    package_name = models.CharField(max_length=200)
    destination = models.CharField(max_length=120, blank=True)

    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    departure_city = models.CharField(max_length=120)
    start_date = models.DateField()
    travellers = models.PositiveIntegerField(default=1)

    special_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.booking_id:
            self.booking_id = generate_unique_id("PK")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.booking_id} - {self.package_name}"


class VisaBooking(models.Model):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    booking_id = models.CharField(max_length=14, unique=True, editable=False)

    country = models.CharField(max_length=100)
    visa_type = models.CharField(max_length=50)
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    passport_no = models.CharField(max_length=50, blank=True)
    start_date = models.DateField()
    urgent = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.booking_id:
            self.booking_id = generate_unique_id("ETV")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.booking_id} - {self.country} Visa"


class TourBooking(models.Model):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    booking_id = models.CharField(max_length=14, unique=True, editable=False)

    tour_code = models.CharField(max_length=10)
    tour_name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    category = models.CharField(max_length=50)

    full_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=25)
    travellers = models.PositiveIntegerField(default=1)
    date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.booking_id:
            self.booking_id = generate_unique_id("ETT")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.booking_id} - {self.tour_name}"


class GuideBooking(models.Model):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    booking_id = models.CharField(max_length=14, unique=True, editable=False)

    guide_code = models.CharField(max_length=10)
    guide_name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    language = models.CharField(max_length=100)
    guide_type = models.CharField(max_length=50)

    date = models.DateField()
    hours = models.PositiveIntegerField(default=6)

    full_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=25)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.booking_id:
            self.booking_id = generate_unique_id("ETG")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.booking_id} - {self.guide_name}"


class TaxiBooking(models.Model):
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    booking_id = models.CharField(max_length=14, unique=True, editable=False)

    taxi = models.ForeignKey(Taxi, null=True, blank=True, on_delete=models.SET_NULL)

    taxi_code = models.CharField(max_length=20)
    taxi_name = models.CharField(max_length=200)

    pickup = models.CharField(max_length=200)
    drop = models.CharField(max_length=200)
    trip_type = models.CharField(max_length=50)
    car_type = models.CharField(max_length=50)

    trip_date = models.DateField()
    trip_time = models.CharField(max_length=20)

    passengers = models.IntegerField(default=1)
    full_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=20)
    notes = models.TextField(blank=True)

    price = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.booking_id:
            self.booking_id = generate_unique_id("TX")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.booking_id} - {self.taxi_name}"
