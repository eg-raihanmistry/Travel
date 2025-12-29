from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User

from datetime import date

from .models import (
    Train, Bus, Flight, Taxi, Hotel, Ship,
    TrainBooking, BusBooking, FlightBooking,
    HotelBooking, ShipBooking, Package, PackageBooking,
    Visa, VisaBooking, Tour, TourBooking,
    Guide, GuideBooking, TaxiBooking
)

def home(request):
    return render(request, "home.html")

def base(request):
    return render(request, "base.html")

def other(request):
    return render(request, "other.html")

def offers(request):
    return render(request, "offers.html")

def support(request):
    return render(request, "support.html")


def register_user(request):
    if request.method == "POST":
        full_name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(email=email).exists():
            return render(request, "login.html", {"error": "Email already registered!"})

        username = email.split("@")[0]
        base_username = username
        c = 1
        while User.objects.filter(username=username).exists():
            username = f"{base_username}{c}"
            c += 1

        User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=full_name
        )

        return redirect("login")
    return render(request, "login.html")


def login_user(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user_obj = User.objects.get(email=email)
            username = user_obj.username
        except User.DoesNotExist:
            return render(request, "login.html", {"error": "Invalid email or password"})

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("home")

        return render(request, "login.html", {"error": "Invalid email or password"})

    return render(request, "login.html")


def logout_user(request):
    logout(request)
    return redirect("login")


@login_required
def bookings_view(request):

    all_bookings = []

    def get_status(jdate):
        today = date.today()
        if jdate == today:
            return "today"
        elif jdate > today:
            return "upcoming"
        return "completed"

    # TRAIN BOOKINGS
    for b in TrainBooking.objects.filter(user=request.user):
        all_bookings.append({
            "booking_type": "train",
            "title": b.train_name,
            "from_place": b.from_place,
            "to_place": b.to_place,
            "journey_date": b.journey_date,
            "class_type": b.class_type,
            "quota": "",
            "status": get_status(b.journey_date),
            "created_at": b.created_at,
            "id": b.booking_id,
        })

    # BUS BOOKINGS
    for b in BusBooking.objects.filter(user=request.user):
        all_bookings.append({
            "booking_type": "bus",
            "title": b.bus_name,
            "from_place": b.from_place,
            "to_place": b.to_place,
            "journey_date": b.journey_date,
            "class_type": b.bus_type,
            "quota": "",
            "status": get_status(b.journey_date),
            "created_at": b.created_at,
            "id": b.booking_id,
        })

    # FLIGHT BOOKINGS
    for b in FlightBooking.objects.filter(user=request.user):
        all_bookings.append({
            "booking_type": "flight",
            "title": b.flight_name,
            "from_place": b.from_place,
            "to_place": b.to_place,
            "journey_date": b.journey_date,
            "class_type": b.flight_class,
            "quota": "",
            "status": get_status(b.journey_date),
            "created_at": b.created_at,
            "id": b.booking_id,
        })

    # TAXI BOOKINGS
    for b in TaxiBooking.objects.filter(user=request.user):
        all_bookings.append({
            "booking_type": "taxi",
            "title": b.taxi_name,
            "from_place": b.pickup,
            "to_place": b.drop,
            "journey_date": b.trip_date,
            "class_type": b.car_type,
            "quota": "",
            "status": get_status(b.trip_date),
            "created_at": b.created_at,
            "id": b.booking_id,
        })

    # HOTEL BOOKINGS
    for b in HotelBooking.objects.filter(user=request.user):
        all_bookings.append({
            "booking_type": "hotel",
            "title": b.hotel_name,
            "from_place": b.check_in,
            "to_place": b.check_out,
            "journey_date": b.check_in,
            "class_type": "Room",
            "quota": "",
            "status": get_status(b.check_in),
            "created_at": b.created_at,
            "id": b.booking_id,
        })

    # SHIP BOOKINGS
    for b in ShipBooking.objects.filter(user=request.user):
        all_bookings.append({
            "booking_type": "ship",
            "title": b.ship_name,
            "from_place": b.from_place,
            "to_place": b.to_place,
            "journey_date": b.journey_date,
            "class_type": b.cabin_type,
            "quota": "",
            "status": get_status(b.journey_date),
            "created_at": b.created_at,
            "id": b.booking_id,
        })

    # PACKAGE BOOKINGS
    for b in PackageBooking.objects.filter(user=request.user):
        all_bookings.append({
            "booking_type": "package",
            "title": b.package_name,
            "from_place": b.departure_city,
            "to_place": b.destination,
            "journey_date": b.start_date,
            "class_type": "",
            "quota": "",
            "status": get_status(b.start_date),
            "created_at": b.created_at,
            "id": b.booking_id,
        })

    # VISA BOOKINGS
    for b in VisaBooking.objects.filter(user=request.user):
        all_bookings.append({
            "booking_type": "visa",
            "title": f"{b.country} Visa",
            "from_place": "",
            "to_place": "",
            "journey_date": b.start_date,
            "class_type": b.visa_type,
            "quota": "",
            "status": get_status(b.start_date),
            "created_at": b.created_at,
            "id": b.booking_id,
        })

    # TOUR BOOKINGS
    for b in TourBooking.objects.filter(user=request.user):
        all_bookings.append({
            "booking_type": "tour",
            "title": b.tour_name,
            "from_place": b.city,
            "to_place": b.city,
            "journey_date": b.date,
            "class_type": b.category,
            "quota": "",
            "status": get_status(b.date),
            "created_at": b.created_at,
            "id": b.booking_id,
        })

    # GUIDE BOOKINGS
    for b in GuideBooking.objects.filter(user=request.user):
        all_bookings.append({
            "booking_type": "guide",
            "title": b.guide_name,
            "from_place": b.city,
            "to_place": b.city,
            "journey_date": b.date,
            "class_type": b.language,
            "quota": "",
            "status": get_status(b.date),
            "created_at": b.created_at,
            "id": b.booking_id,
        })

    # FINAL SORT (LATEST FIRST)
    all_bookings = sorted(all_bookings, key=lambda x: x["created_at"], reverse=True)

    return render(request, "bookings.html", {"bookings": all_bookings})

@login_required
def delete_booking(request, booking_type, booking_id):

    MODEL_MAP = {
        "train": TrainBooking,
        "bus": BusBooking,
        "taxi": TaxiBooking,
        "hotel": HotelBooking,
        "flight": FlightBooking,
        "ship": ShipBooking,
        "package": PackageBooking,
        "visa": VisaBooking,
        "tour": TourBooking,
        "guide": GuideBooking,
    }

    Model = MODEL_MAP.get(booking_type)

    if not Model:
        messages.error(request, "Invalid booking type")
        return redirect("bookings")

    try:
        booking = Model.objects.get(booking_id=booking_id, user=request.user)
        booking.delete()
        messages.success(request, "Booking deleted successfully!")
    except Model.DoesNotExist:
        messages.error(request, "Booking not found")

    return redirect("bookings")

def train_list(request):
    trains = Train.objects.all()
    return render(request, "train_book.html", {"trains": trains})


@login_required
def train_booking_form(request, train_id):
    train = get_object_or_404(Train, train_number=train_id)

    if request.method == "POST":
        booking = TrainBooking.objects.create(
            user=request.user,
            train=train,
            train_name=train.train_name,
            from_place=train.from_place,
            to_place=train.to_place,
            departure_time=train.departure_time,
            journey_date=request.POST.get("journey_date"),
            travellers=request.POST.get("travellers"),
            class_type=request.POST.get("class_type"),
        )
        return redirect("train_booking_success", booking_id=booking.booking_id)

    return render(request, "train_booking_form.html", {"train": train})


def train_booking_success(request, booking_id):
    booking = get_object_or_404(TrainBooking, booking_id=booking_id)
    return render(request, "train_booking_success.html", {"booking": booking})

def bus_list(request):
    buses = Bus.objects.all()
    return render(request, "bus_booking.html", {"buses": buses})


@login_required
def bus_booking_form(request, bus_id):
    bus = get_object_or_404(Bus, bus_code=bus_id)

    if request.method == "POST":
        booking = BusBooking.objects.create(
            user=request.user,
            bus=bus,
            bus_code=bus.bus_code,
            bus_name=bus.bus_name,
            bus_type=bus.bus_type,
            from_place=bus.from_place,
            to_place=bus.to_place,
            departure_time=bus.departure_time,
            passengers=request.POST.get("passengers"),
            journey_date=request.POST.get("journey_date"),
            full_name=request.POST.get("full_name"),
            phone=request.POST.get("phone"),
        )
        return redirect("bus_booking_success", booking_id=booking.booking_id)

    return render(request, "bus_booking_form.html", {"bus": bus})


def bus_booking_success(request, booking_id):
    booking = get_object_or_404(BusBooking, booking_id=booking_id)
    return render(request, "bus_booking_success.html", {"booking": booking})

def flight_list(request):
    flights = Flight.objects.all()
    return render(request, "flight_booking.html", {"flights": flights})


@login_required
def flight_booking_form(request, flight_id):
    flight = get_object_or_404(Flight, flight_code=flight_id)

    if request.method == "POST":
        booking = FlightBooking.objects.create(
            user=request.user,
            flight=flight,
            flight_code=flight.flight_code,
            flight_name=flight.flight_name,
            from_place=flight.from_place,
            to_place=flight.to_place,
            time=flight.departure_time,
            flight_class=request.POST.get("flight_class"),
            passengers=request.POST.get("passengers"),
            journey_date=request.POST.get("journey_date"),
            full_name=request.POST.get("full_name"),
            phone=request.POST.get("phone"),
        )
        return redirect("flight_booking_success", booking_id=booking.booking_id)

    return render(request, "flight_booking_form.html", {"flight": flight})


def flight_booking_success(request, booking_id):
    booking = get_object_or_404(FlightBooking, booking_id=booking_id)
    return render(request, "flight_booking_success.html", {"booking": booking})

def ship_list(request):
    ships = Ship.objects.all()
    return render(request, "ship_booking.html", {"ships": ships})


@login_required
def ship_booking_form(request):

    if request.method == "POST":

        booking = ShipBooking.objects.create(
            user=request.user,
            ship_code=request.POST.get("ship_code"),
            ship_name=request.POST.get("ship_name"),
            from_place=request.POST.get("from_place"),
            to_place=request.POST.get("to_place"),
            journey_date=request.POST.get("journey_date"),
            time=request.POST.get("time"),
            cabin_type=request.POST.get("cabin_type"),
            passengers=request.POST.get("passengers"),
            full_name=request.POST.get("full_name"),
            phone=request.POST.get("phone"),
        )

        return redirect("ship_booking_success", booking_id=booking.booking_id)

    return render(request, "ship_booking_form.html")


def ship_booking_success(request, booking_id):
    booking = get_object_or_404(ShipBooking, booking_id=booking_id)
    return render(request, "ship_booking_success.html", {"booking": booking})

def taxi_list(request):
    taxis = Taxi.objects.all()
    return render(request, "taxi_booking.html", {"taxis": taxis})


@login_required
def taxi_booking_form(request, taxi_id):
    taxi = get_object_or_404(Taxi, taxi_code=taxi_id)

    if request.method == "POST":
        booking = TaxiBooking.objects.create(
            user=request.user,
            taxi=taxi,
            taxi_code=taxi.taxi_code,
            taxi_name=taxi.name,
            pickup=request.POST.get("pickup"),
            drop=request.POST.get("drop"),
            trip_type=request.POST.get("trip_type"),
            car_type=taxi.car_type,
            trip_date=request.POST.get("trip_date"),
            trip_time=request.POST.get("trip_time"),
            passengers=request.POST.get("passengers"),
            full_name=request.POST.get("full_name"),
            phone=request.POST.get("phone"),
            notes=request.POST.get("notes", ""),
            price=taxi.price,
        )

        return redirect("taxi_booking_success", booking_id=booking.booking_id)

    return render(request, "taxi_booking_form.html", {"taxi": taxi})


def taxi_booking_success(request, booking_id):
    booking = get_object_or_404(TaxiBooking, booking_id=booking_id)
    return render(request, "taxi_booking_success.html", {"booking": booking})

def hotel_list(request):
    hotels = Hotel.objects.all()
    return render(request, "hotels.html", {"hotels": hotels})


@login_required
def hotel_booking_form(request, hotel_id):
    hotel = get_object_or_404(Hotel, hotel_code=hotel_id)

    if request.method == "POST":
        booking = HotelBooking.objects.create(
            user=request.user,
            hotel=hotel,
            hotel_code=hotel.hotel_code,
            hotel_name=hotel.name,
            full_name=request.POST.get("full_name"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            check_in=request.POST.get("check_in"),
            check_out=request.POST.get("check_out"),
            guests=request.POST.get("guests"),
            rooms=request.POST.get("rooms"),
            special_requests=request.POST.get("special_requests"),
        )
        return redirect("hotel_booking_success", booking_id=booking.booking_id)

    return render(request, "hotel_booking_form.html", {"hotel": hotel})


def hotel_booking_success(request, booking_id):
    booking = get_object_or_404(HotelBooking, booking_id=booking_id)
    return render(request, "hotel_booking_success.html", {"booking": booking})

def holiday_list(request):
    packages = Package.objects.all()
    return render(request, "holiday.html", {"packages": packages})


@login_required
def package_booking_form(request):

    if request.method == "POST":
        booking = PackageBooking.objects.create(
            user=request.user,
            package_code=request.POST.get("package_code"),
            package_name=request.POST.get("package_name"),
            destination=request.POST.get("destination"),
            full_name=request.POST.get("full_name"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            departure_city=request.POST.get("departure_city"),
            start_date=request.POST.get("start_date"),
            travellers=request.POST.get("travellers"),
            special_notes=request.POST.get("special_notes"),
        )
        return redirect("package_booking_success", booking_id=booking.booking_id)

    return render(request, "package_booking_form.html")


def package_booking_success(request, booking_id):
    booking = get_object_or_404(PackageBooking, booking_id=booking_id)
    return render(request, "package_booking_success.html", {"booking": booking})

def visa_list(request):
    visas = Visa.objects.all()
    return render(request, "visa.html", {"visas": visas})


@login_required
def visa_booking_form(request):
    if request.method == "POST":
        booking = VisaBooking.objects.create(
            user=request.user,
            country=request.POST.get("country"),
            visa_type=request.POST.get("visa_type"),
            full_name=request.POST.get("full_name"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            passport_no=request.POST.get("passport_no"),
            start_date=request.POST.get("start_date"),
            urgent=True if request.POST.get("urgent") else False,
        )
        return redirect("visa_booking_success", booking_id=booking.booking_id)

    return render(request, "visa_booking_form.html")


def visa_booking_success(request, booking_id):
    booking = get_object_or_404(VisaBooking, booking_id=booking_id)
    return render(request, "visa_booking_success.html", {"booking": booking})

def tour_list(request):
    tours = Tour.objects.all()
    return render(request, "tours.html", {"tours": tours})


@login_required
def tour_booking_form(request):
    if request.method == "POST":
        booking = TourBooking.objects.create(
            user=request.user,
            tour_code=request.POST.get("tour_code"),
            tour_name=request.POST.get("tour_name"),
            city=request.POST.get("city"),
            category=request.POST.get("category"),
            full_name=request.POST.get("full_name"),
            phone=request.POST.get("phone"),
            travellers=request.POST.get("travellers"),
            date=request.POST.get("date"),
        )
        return redirect("tour_booking_success", booking_id=booking.booking_id)

    return render(request, "tour_booking_form.html")


def tour_booking_success(request, booking_id):
    booking = get_object_or_404(TourBooking, booking_id=booking_id)
    return render(request, "tour_booking_success.html", {"booking": booking})

@login_required
def guide_list(request):
    guides = Guide.objects.all()
    return render(request, "guides.html", {"guides": guides})


@login_required
def guide_booking_form(request):
    if request.method == "POST":
        booking = GuideBooking.objects.create(
            user=request.user,
            guide_code=request.POST.get("guide_code"),
            guide_name=request.POST.get("guide_name"),
            city=request.POST.get("city"),
            language=request.POST.get("language"),
            guide_type=request.POST.get("guide_type"),
            date=request.POST.get("date"),
            hours=request.POST.get("hours"),
            full_name=request.POST.get("full_name"),
            phone=request.POST.get("phone"),
        )
        return redirect("guide_booking_success", booking_id=booking.booking_id)

    return render(request, "guide_booking_form.html")


def guide_booking_success(request, booking_id):
    booking = get_object_or_404(GuideBooking, booking_id=booking_id)
    return render(request, "guide_booking_success.html", {"booking": booking})

@staff_member_required
def admin_dashboard(request):
    context = {
        "train_count": Train.objects.count(),
        "bus_count": Bus.objects.count(),
        "taxi_count": Taxi.objects.count(),
        "hotel_count": Hotel.objects.count(),
        "flight_count": Flight.objects.count(),
        "ship_count": Ship.objects.count(),
        "package_count": Package.objects.count(),
        "visa_count": Visa.objects.count(),
        "tour_count": Tour.objects.count(),
        "guides_count": Guide.objects.count(),

        "booking_total": (
            TrainBooking.objects.count() +
            BusBooking.objects.count() +
            TaxiBooking.objects.count() +
            HotelBooking.objects.count() +
            FlightBooking.objects.count() +
            ShipBooking.objects.count() +
            PackageBooking.objects.count() +
            VisaBooking.objects.count() +
            TourBooking.objects.count() +
            GuideBooking.objects.count()
        ),

        "user_count": User.objects.count(),
    }

    return render(request, "admin_dashboard.html", context)
