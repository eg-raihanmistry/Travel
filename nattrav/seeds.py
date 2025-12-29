from nattrav.models import (
    Train, Bus, Flight, Taxi, Ship, Hotel,
    Package, Guide, Tour, Visa
)

local_trains = [
    ("L101", "Sealdah–Barasat Local", "Sealdah", "Barasat", "05:30", "06:15", 500),
    ("L102", "Sealdah–Barasat Local", "Sealdah", "Barasat", "06:15", "07:00", 500),
    ("L103", "Sealdah–Barasat Local", "Sealdah", "Barasat", "07:30", "08:10", 500),
    ("L104", "Barasat–Sealdah Local", "Barasat", "Sealdah", "08:00", "08:45", 500),
    ("L105", "Barasat–Sealdah Local", "Barasat", "Sealdah", "09:15", "10:00", 500),
    ("L106", "Bidhan Nagar–Sealdah Local", "Bidhan Nagar", "Sealdah", "10:30", "10:50", 500),
    ("L107", "Sealdah–Bidhan Nagar Local", "Sealdah", "Bidhan Nagar", "12:15", "12:35", 500),
    ("L108", "Sealdah–Ultadanga Local", "Sealdah", "Ultadanga", "14:00", "14:20", 500),
    ("L109", "Ultadanga–Sealdah Local", "Ultadanga", "Sealdah", "16:10", "16:30", 500),
    ("L110", "Sealdah–Barasat Local", "Sealdah", "Barasat", "18:30", "19:15", 500),
    ("L111", "Barasat–Sealdah Local", "Barasat", "Sealdah", "20:15", "21:00", 500),
    ("L112", "Sealdah–Barasat Night Local", "Sealdah", "Barasat", "22:00", "22:45", 500),

    ("M201", "Dum Dum–Noapara Metro", "Dum Dum", "Noapara", "07:05", "07:20", 400),
    ("M202", "Noapara–Dum Dum Metro", "Noapara", "Dum Dum", "07:30", "07:45", 400),
    ("M203", "Esplanade–Park Street Metro", "Esplanade", "Park Street", "09:10", "09:15", 400),
    ("M204", "Park Street–Esplanade Metro", "Park Street", "Esplanade", "09:25", "09:30", 400),
    ("M205", "Dum Dum–Esplanade Metro", "Dum Dum", "Esplanade", "11:00", "11:20", 400),
    ("M206", "Esplanade–Dum Dum Metro", "Esplanade", "Dum Dum", "17:30", "17:50", 400),
    ("M207", "Noapara–Esplanade Metro", "Noapara", "Esplanade", "19:00", "19:25", 400),
    ("M208", "Esplanade–Noapara Metro", "Esplanade", "Noapara", "21:00", "21:25", 400),
]

long_trains = [
    ("12301", "Kolkata Rajdhani Express", "Howrah", "New Delhi", "16:55", "500", 1200),
    ("12302", "Howrah–New Delhi Superfast", "Howrah", "New Delhi", "20:05", "550", 1200),
    ("12322", "Kolkata Mail", "Howrah", "Mumbai", "21:30", "900", 1500),
    ("12321", "Mumbai–Howrah Mail", "Mumbai", "Howrah", "19:45", "950", 1500),
    ("12510", "Sealdah–New Delhi Express", "Sealdah", "New Delhi", "13:15", "300", 1100),
    ("12509", "New Delhi–Sealdah Express", "New Delhi", "Sealdah", "19:40", "310", 1100),
    ("12841", "Coromandel Express", "Howrah", "Chennai", "15:00", "1000", 1300),
    ("12842", "Chennai–Howrah Coromandel", "Chennai", "Howrah", "07:00", "1015", 1300),
    ("12863", "Howrah–Yesvantpur Express", "Howrah", "Bengaluru", "20:35", "1150", 1000),
    ("12864", "Yesvantpur–Howrah Express", "Bengaluru", "Howrah", "11:00", "1180", 1000),
    ("12518", "Kolkata–Guwahati Superfast", "Kolkata", "Guwahati", "21:45", "650", 800),
    ("12519", "Guwahati–Kolkata Superfast", "Guwahati", "Kolkata", "18:05", "640", 800),
    ("12610", "Kolkata–Hyderabad Express", "Kolkata", "Hyderabad", "12:25", "720", 900),
    ("12611", "Hyderabad–Kolkata Express", "Hyderabad", "Kolkata", "15:30", "725", 900),
]

for tid, name, frm, to, dep, arr, seats in local_trains + long_trains:
    Train.objects.get_or_create(
        train_number=tid,
        defaults={
            "train_name": name,
            "from_place": frm,
            "to_place": to,
            "departure_time": dep,
            "arrival_time": arr,
            "seats_available": seats
        }
    )

print("✔ Trains added!")

from nattrav.models import Bus

buses = [
    ("B101", "Kolkata → Digha AC Seater", "Kolkata", "Digha", "07:30", "AC Seater", 40),
    ("B102", "Kolkata → Siliguri Sleeper", "Kolkata", "Siliguri", "21:00", "AC Sleeper", 38),
    ("B103", "Barasat → Durgapur Non-AC", "Barasat", "Durgapur", "14:00", "Non-AC Seater", 45),
    ("B104", "Dumdum → Burdwan AC", "Dumdum", "Burdwan", "18:15", "AC Seater", 40),
    ("B105", "Kolkata → Bankura Sleeper", "Kolkata", "Bankura", "22:30", "AC Sleeper", 36),
]

for bus_id, name, frm, to, time, bus_type, seats in buses:
    Bus.objects.get_or_create(
        bus_code=bus_id,
        defaults={
            "bus_name": name,
            "from_place": frm,
            "to_place": to,
            "departure_time": time,
            "bus_type": bus_type,
            "seats_available": seats,
        }
    )

print("✔ Buses added!")

flights = [
    ("F101", "Kolkata → Delhi | IndiGo", "Kolkata", "Delhi", "08:30", "Economy", 220),
    ("F102", "Mumbai → Dubai | Emirates", "Mumbai", "Dubai", "01:55", "Economy", 300),
    ("F103", "Kolkata → Bengaluru | Air India", "Kolkata", "Bengaluru", "19:40", "Premium Economy", 180),
    ("F104", "Delhi → London | British Airways", "Delhi", "London", "10:15", "Business", 180),
    ("F105", "Delhi → New York | Air India", "Delhi", "New York", "21:30", "Business", 180),
    ("F106", "Kolkata → Chennai | IndiGo", "Kolkata", "Chennai", "12:45", "Economy", 220),
    ("F107", "Mumbai → Singapore | Singapore Air", "Mumbai", "Singapore", "06:20", "Premium Economy", 240),
    ("F108", "Hyderabad → Kolkata | SpiceJet", "Hyderabad", "Kolkata", "16:10", "Economy", 200),
]

for code, name, frm, to, time, cls, seats in flights:
    Flight.objects.get_or_create(
        flight_code=code,
        defaults={
            "flight_name": name,
            "from_place": frm,
            "to_place": to,
            "departure_time": time,
            "flight_class": cls,
            "seats_available": seats,
        }
    )

print("✔ Flights added!")

guides = [
    ("G01", "Rahul Sen", "Kolkata", "Bengali", "Cultural"),
    ("G02", "Ayesha Sharma", "Delhi", "Hindi", "City Walk"),
    ("G03", "John Francis", "Goa", "English", "Adventure"),
    ("G04", "Priya Nair", "Chennai", "Tamil", "Cultural"),
    ("G05", "Sahil Khan", "Mumbai", "Hindi", "Wildlife"),
    ("G06", "Liam Parker", "Delhi", "English", "City Walk"),
    ("G07", "Deepak Verma", "Jaipur", "Hindi", "Cultural"),
    ("G08", "Maya Kapoor", "Udaipur", "English", "City Walk"),
    ("G09", "Arun Das", "Kolkata", "Bengali", "Wildlife"),
    ("G10", "Zara Ahmed", "Hyderabad", "Hindi", "Cultural"),
    ("G11", "Chris Dsouza", "Goa", "English", "City Walk"),
    ("G12", "Neha Patil", "Pune", "Marathi", "Adventure"),
    ("G13", "Vikram Singh", "Shimla", "Hindi", "Mountain"),
    ("G14", "Tanishq Rao", "Bangalore", "Kannada", "City Walk"),
    ("G15", "Fatima Noor", "Lucknow", "Urdu", "Cultural"),
    ("G16", "Rohan Chatterjee", "Darjeeling", "Nepali", "Mountain"),
]

for code, name, city, language, guide_type in guides:
    Guide.objects.get_or_create(
        guide_code=code,
        defaults={
            "guide_name": name,
            "city": city,
            "language": language,
            "guide_type": guide_type,
        }
    )

print("✔ Guides added!")

packages = [
    {"pkg_code": "PK42", "name": "Kedarnath & Badrinath Pilgrimage 6D/5N", "city": "Haridwar", "country": "India", "days": 6, "type": "Family", "price": 18999},
    {"pkg_code": "PK43", "name": "Kanyakumari–Rameshwaram–Madurai Circuit 5D/4N", "city": "Madurai", "country": "India", "days": 5, "type": "Family", "price": 23999},
    {"pkg_code": "PK44", "name": "Gokarna + Murudeshwar Beach Retreat 4D/3N", "city": "Gokarna", "country": "India", "days": 4, "type": "Adventure", "price": 12999},
    {"pkg_code": "PK45", "name": "Auli Snow & Skiing Trip 5D/4N", "city": "Auli", "country": "India", "days": 5, "type": "Adventure", "price": 27999},
    {"pkg_code": "PK46", "name": "Ladakh Pangong + Nubra 6D/5N", "city": "Leh", "country": "India", "days": 6, "type": "Adventure", "price": 34999},
    {"pkg_code": "PK67", "name": "Maldives Water Villa Luxury 5D/4N", "city": "Male", "country": "Maldives", "days": 5, "type": "Honeymoon", "price": 119999},
    {"pkg_code": "PK60", "name": "Vietnam Hanoi + Ha Long Bay Cruise 6D/5N", "city": "Hanoi", "country": "Vietnam", "days": 6, "type": "International", "price": 46999},
    {"pkg_code": "PK63", "name": "Egypt Cairo + Pyramids + Nile Cruise 8D/7N", "city": "Cairo", "country": "Egypt", "days": 8, "type": "International", "price": 149999},
    {"pkg_code": "PK64", "name": "Turkey Istanbul + Cappadocia Hot Air Balloon 6D/5N", "city": "Istanbul", "country": "Turkey", "days": 6, "type": "International", "price": 79999},
    {"pkg_code": "PK69", "name": "Bora Bora French Polynesia Luxury 7D/6N", "city": "Bora Bora", "country": "French Polynesia", "days": 7, "type": "Honeymoon", "price": 229999},
]

for pkg in packages:
    Package.objects.get_or_create(pkg_code=pkg["pkg_code"], defaults=pkg)

print("✔ Packages added!")

hotels = [
    {"hotel_code":"H001","name":"The Oberoi Grand","city":"Kolkata","price_per_night":6800,"rating":5,"type":"Luxury"},
    {"hotel_code":"H002","name":"Park Street Inn","city":"Kolkata","price_per_night":3200,"rating":4,"type":"Business"},
    {"hotel_code":"H003","name":"Marine View Hotel","city":"Mumbai","price_per_night":9500,"rating":5,"type":"Premium"},
    {"hotel_code":"H004","name":"City Link Residency","city":"Mumbai","price_per_night":4100,"rating":4,"type":"Business"},
    {"hotel_code":"H005","name":"Connaught Place Suites","city":"Delhi","price_per_night":7200,"rating":5,"type":"Luxury"},
    {"hotel_code":"H006","name":"Delhi Central Inn","city":"Delhi","price_per_night":2900,"rating":3,"type":"Budget"},
    {"hotel_code":"H007","name":"Tech Park Hotel","city":"Bengaluru","price_per_night":5400,"rating":4,"type":"Business"},
    {"hotel_code":"H008","name":"Garden City Stay","city":"Bengaluru","price_per_night":3100,"rating":4,"type":"Boutique"},
    {"hotel_code":"H009","name":"Marina Bay Residency","city":"Mumbai","price_per_night":4800,"rating":4,"type":"Business"},
    {"hotel_code":"H010","name":"Temple View Lodge","city":"Chennai","price_per_night":2600,"rating":3,"type":"Budget"},
    {"hotel_code":"H011","name":"Charminar Palace","city":"Hyderabad","price_per_night":5500,"rating":4,"type":"Premium"},
    {"hotel_code":"H012","name":"HiTech City Stay","city":"Hyderabad","price_per_night":3700,"rating":4,"type":"Business"},
    {"hotel_code":"H013","name":"Sea View Resort","city":"Goa","price_per_night":6200,"rating":5,"type":"Resort"},
    {"hotel_code":"H014","name":"Calangute Beach Inn","city":"Goa","price_per_night":3500,"rating":4,"type":"Resort"},
    {"hotel_code":"H015","name":"Pink City Palace","city":"Jaipur","price_per_night":5800,"rating":5,"type":"Heritage"},
    {"hotel_code":"H016","name":"Jaipur City Residency","city":"Jaipur","price_per_night":2800,"rating":3,"type":"Budget"},
    {"hotel_code":"H017","name":"Backwater Retreat","city":"Kochi","price_per_night":5200,"rating":4,"type":"Resort"},
    {"hotel_code":"H018","name":"Fort Kochi Stay","city":"Kochi","price_per_night":3000,"rating":4,"type":"Boutique"},
    {"hotel_code":"H019","name":"Skyline Hotel","city":"Pune","price_per_night":4300,"rating":4,"type":"Business"},
    {"hotel_code":"H020","name":"Pune Central Inn","city":"Pune","price_per_night":2700,"rating":3,"type":"Budget"},
    {"hotel_code":"H021","name":"Sabarmati Riverside Hotel","city":"Ahmedabad","price_per_night":3900,"rating":4,"type":"Business"},
    {"hotel_code":"H022","name":"Ahmedabad Express Inn","city":"Ahmedabad","price_per_night":2500,"rating":3,"type":"Budget"},
    {"hotel_code":"H023","name":"Lake View Retreat","city":"Udaipur","price_per_night":7600,"rating":5,"type":"Luxury"},
    {"hotel_code":"H024","name":"City Palace Residency","city":"Udaipur","price_per_night":3600,"rating":4,"type":"Boutique"},
    {"hotel_code":"H025","name":"Mall Road Heights","city":"Manali","price_per_night":4200,"rating":4,"type":"Mountain"},
    {"hotel_code":"H026","name":"Snow View Lodge","city":"Manali","price_per_night":3100,"rating":4,"type":"Mountain"},
    {"hotel_code":"H027","name":"Shimla Ridge Hotel","city":"Shimla","price_per_night":4500,"rating":4,"type":"Mountain"},
    {"hotel_code":"H028","name":"Pine Tree Stay","city":"Shimla","price_per_night":2900,"rating":3,"type":"Budget"},
    {"hotel_code":"H029","name":"Himalayan View Hotel","city":"Darjeeling","price_per_night":4700,"rating":4,"type":"Mountain"},
    {"hotel_code":"H030","name":"Tea Garden Inn","city":"Darjeeling","price_per_night":3200,"rating":4,"type":"Boutique"},
    {"hotel_code":"H031","name":"Ooty Valley Resort","city":"Ooty","price_per_night":4400,"rating":4,"type":"Resort"},
    {"hotel_code":"H032","name":"Hilltop Stay","city":"Ooty","price_per_night":2800,"rating":3,"type":"Budget"},
    {"hotel_code":"H033","name":"Mussoorie Clouds Inn","city":"Mussoorie","price_per_night":4300,"rating":4,"type":"Mountain"},
    {"hotel_code":"H034","name":"Valley View Retreat","city":"Mussoorie","price_per_night":3500,"rating":4,"type":"Boutique"},
    {"hotel_code":"H035","name":"Ganga Riverside Stay","city":"Rishikesh","price_per_night":3600,"rating":4,"type":"Retreat"},
    {"hotel_code":"H036","name":"Yoga Valley Resort","city":"Rishikesh","price_per_night":4100,"rating":4,"type":"Retreat"},
    {"hotel_code":"H037","name":"Ghat View Hotel","city":"Varanasi","price_per_night":3400,"rating":4,"type":"Heritage"},
    {"hotel_code":"H038","name":"Kashi Heritage Inn","city":"Varanasi","price_per_night":2600,"rating":3,"type":"Budget"},
    {"hotel_code":"H039","name":"Taj View Hotel","city":"Agra","price_per_night":5200,"rating":5,"type":"Premium"},
    {"hotel_code":"H040","name":"Agra Central Lodge","city":"Agra","price_per_night":2800,"rating":3,"type":"Budget"},
    {"hotel_code":"H041","name":"Golden Beach Resort","city":"Puri","price_per_night":4100,"rating":4,"type":"Resort"},
    {"hotel_code":"H042","name":"Jagannath Dham Stay","city":"Puri","price_per_night":2600,"rating":3,"type":"Budget"},
    {"hotel_code":"H043","name":"Temple City Inn","city":"Bhubaneswar","price_per_night":3300,"rating":4,"type":"Business"},
    {"hotel_code":"H044","name":"Bhubaneswar Residency","city":"Bhubaneswar","price_per_night":2700,"rating":3,"type":"Budget"},
    {"hotel_code":"H045","name":"Brahmaputra View Hotel","city":"Guwahati","price_per_night":3600,"rating":4,"type":"Business"},
    {"hotel_code":"H046","name":"City Hub Guwahati","city":"Guwahati","price_per_night":2600,"rating":3,"type":"Budget"},
    {"hotel_code":"H047","name":"Pine Hills Hotel","city":"Shillong","price_per_night":4200,"rating":4,"type":"Mountain"},
    {"hotel_code":"H048","name":"Shillong Valley Inn","city":"Shillong","price_per_night":3100,"rating":4,"type":"Boutique"},
    {"hotel_code":"H049","name":"Dubai Marina Suites","city":"Dubai","price_per_night":13500,"rating":5,"type":"Luxury"},
    {"hotel_code":"H050","name":"Desert View Resort","city":"Dubai","price_per_night":9200,"rating":4,"type":"Resort"},
    {"hotel_code":"H051","name":"Orchard City Hotel","city":"Singapore","price_per_night":14000,"rating":5,"type":"Premium"},
    {"hotel_code":"H052","name":"Riverfront Inn","city":"Singapore","price_per_night":9800,"rating":4,"type":"Business"},
]

for h in hotels:
    Hotel.objects.get_or_create(
        hotel_code=h["hotel_code"],
        defaults=h
    )

print("✔ Hotels added!")

ships = [
    {"ship_code":"S101", "name":"Kolkata → Haldia Ferry", "from_place":"Kolkata", "to_place":"Haldia",
     "cabin_type":"Deck Seat", "departure_time":"07:00", "price":"₹350"},
    {"ship_code":"S102", "name":"Chennai → Andaman Cruise", "from_place":"Chennai", "to_place":"Port Blair",
     "cabin_type":"AC Cabin", "departure_time":"18:00", "price":"₹8,500"},
    {"ship_code":"S103", "name":"Goa → Mumbai Cruise", "from_place":"Goa", "to_place":"Mumbai",
     "cabin_type":"Luxury Suite", "departure_time":"21:30", "price":"₹12,000"},
    {"ship_code":"S104", "name":"Kochi → Lakshadweep SeaBoat", "from_place":"Kochi", "to_place":"Lakshadweep",
     "cabin_type":"Private Cruise Room", "departure_time":"10:15", "price":"₹14,500"},
    {"ship_code":"S105", "name":"Kolkata → Sundarban Cruise", "from_place":"Kolkata", "to_place":"Sundarban",
     "cabin_type":"AC Cabin", "departure_time":"06:00", "price":"₹5,500"},
    {"ship_code":"S106", "name":"Goa → Cochin Coastal Tour", "from_place":"Goa", "to_place":"Kochi",
     "cabin_type":"Deck Seat", "departure_time":"09:00", "price":"₹7,800"},
]

for s in ships:
    Ship.objects.get_or_create(
        ship_code=s["ship_code"],
        defaults=s
    )

print("✔ Ships added!")

taxis = [
    {"taxi_code":"T001", "name":"Kolkata → Airport Sedan", "from_place":"Kolkata", "to_place":"Airport", "trip_type":"One Way", "car_type":"Sedan", "price":"₹699"},
    {"taxi_code":"T002", "name":"Barasat → Park Street UberX", "from_place":"Barasat", "to_place":"Park Street", "trip_type":"One Way", "car_type":"Hatchback", "price":"₹520"},
    {"taxi_code":"T003", "name":"Airport → Digha SUV", "from_place":"Airport", "to_place":"Digha", "trip_type":"Round Trip", "car_type":"SUV", "price":"₹2500"},
    {"taxi_code":"T004", "name":"Sealdah → Howrah Taxi", "from_place":"Sealdah", "to_place":"Howrah", "trip_type":"Local", "car_type":"Taxi", "price":"₹180"},
    {"taxi_code":"T005", "name":"Kolkata → Siliguri Innova", "from_place":"Kolkata", "to_place":"Siliguri", "trip_type":"Round Trip", "car_type":"SUV", "price":"₹8500"},
    {"taxi_code":"T006", "name":"Dumdum → New Town Prime Sedan", "from_place":"Dumdum", "to_place":"New Town", "trip_type":"One Way", "car_type":"Sedan", "price":"₹480"},
    {"taxi_code":"T007", "name":"Howrah → Behala Mini Taxi", "from_place":"Howrah", "to_place":"Behala", "trip_type":"Local", "car_type":"Taxi", "price":"₹220"},
    {"taxi_code":"T008", "name":"Esplanade → Salt Lake Office Ride", "from_place":"Esplanade", "to_place":"Salt Lake", "trip_type":"One Way", "car_type":"Hatchback", "price":"₹350"},
    {"taxi_code":"T009", "name":"Airport → Haldia SUV", "from_place":"Airport", "to_place":"Haldia", "trip_type":"Round Trip", "car_type":"SUV", "price":"₹3100"},
    {"taxi_code":"T010", "name":"Kolkata → Mandarmani Outstation", "from_place":"Kolkata", "to_place":"Mandarmani", "trip_type":"Round Trip", "car_type":"Sedan", "price":"₹3200"},
    {"taxi_code":"T011", "name":"Barasat → Science City Shuttle", "from_place":"Barasat", "to_place":"Science City", "trip_type":"One Way", "car_type":"Taxi", "price":"₹410"},
    {"taxi_code":"T012", "name":"Kharagpur → Kolkata Junction", "from_place":"Kharagpur", "to_place":"Kolkata", "trip_type":"One Way", "car_type":"Sedan", "price":"₹1700"},
    {"taxi_code":"T013", "name":"Durgapur → Asansol Cab", "from_place":"Durgapur", "to_place":"Asansol", "trip_type":"One Way", "car_type":"Sedan", "price":"₹850"},
    {"taxi_code":"T014", "name":"Silchar → Guwahati Highway Trip", "from_place":"Silchar", "to_place":"Guwahati", "trip_type":"Round Trip", "car_type":"SUV", "price":"₹5200"},
    {"taxi_code":"T015", "name":"Howrah → Airport Local Premium", "from_place":"Howrah", "to_place":"Airport", "trip_type":"One Way", "car_type":"Sedan", "price":"₹650"},
]

for t in taxis:
    Taxi.objects.get_or_create(
        taxi_code=t["taxi_code"],
        defaults=t
    )

print("✔ Taxi added!")

tours = [
    {"tour_code":"T01","name":"Goa Water Sports Combo","location":"Goa","category":"Water","price":2299,
     "summary":"Beach adventure combo with multiple water sports in North Goa.",
     "features":"Jet ski,Banana ride,Bumper ride,Parasailing,Safety gear"},
    {"tour_code":"T02","name":"Manali Paragliding & Snow Point","location":"Manali","category":"Adventure","price":3500,
     "summary":"High-altitude paragliding with scenic snow valley experience.",
     "features":"Paragliding,Snow viewpoint,Professional pilot,Safety kit"},
    {"tour_code":"T03","name":"Delhi City Sightseeing (Full Day)","location":"Delhi","category":"Sightseeing","price":1999,
     "summary":"Guided tour of historical & cultural attractions of Delhi.",
     "features":"India Gate,Qutub Minar,Raj Ghat,Humayun Tomb,AC travel"},
    {"tour_code":"T04","name":"Jaipur Heritage Walking Tour","location":"Jaipur","category":"Cultural","price":1299,
     "summary":"Walk through ancient markets & royal architecture of Jaipur.",
     "features":"Local guide,Street food tasting,Old city walk,Photography points"},
    {"tour_code":"T05","name":"Kaziranga Elephant Safari","location":"Assam","category":"Wildlife","price":4499,
     "summary":"Jungle safari to spot rhinos, deer & wildlife in Kaziranga.",
     "features":"Elephant ride,Jeep safari option,Forest permit,Guide"},
    {"tour_code":"T20","name":"Dubai Desert Safari with BBQ","location":"Dubai","category":"Adventure","price":4200,
     "summary":"Dune bashing + cultural entertainment + BBQ dinner.",
     "features":"4x4 ride,BBQ dinner,Live shows,Dune bashing,PICKUP/DROP"},
    {"tour_code":"T21","name":"Singapore Night Safari","location":"Singapore","category":"Wildlife","price":5600,
     "summary":"Unique night zoo experience with tram ride & animal shows.",
     "features":"Night tram,Shows,Guide,Pickup (optional)"},
    {"tour_code":"T22","name":"Bangkok City Temple Tour","location":"Bangkok","category":"Cultural","price":2600,
     "summary":"Visits to Wat Arun, Golden Buddha & major temples.",
     "features":"English guide,Temple entry optional,Transport included"},
    {"tour_code":"T23","name":"Bali Nusa Penida Island Trip","location":"Bali","category":"Water","price":6100,
     "summary":"Full-day island trip with beaches and snorkelling.",
     "features":"Boat ride,Snorkelling gear,Kelingking beach,Cristal Bay"},
]

for t in tours:
    Tour.objects.get_or_create(tour_code=t["tour_code"], defaults=t)

print("✔ Tours added!")

visa_data = [
    {"visa_code":"V01","name":"Dubai Tourist Visa (30 Days)","country":"UAE","region":"MiddleEast","visa_type":"Tourist",
     "price":6500,"summary":"Short stay tourist visa ideal for travel, shopping and leisure.",
     "features":"30 days single entry visa,Document verification,Application submission,Flight & hotel support"},
    {"visa_code":"V02","name":"Dubai Tourist Visa (60 Days)","country":"UAE","region":"MiddleEast","visa_type":"Tourist",
     "price":8200,"summary":"Extended Dubai stay suitable for long tourism or family visits.",
     "features":"60 days visa,Document support,Travel insurance optional"},
    {"visa_code":"V03","name":"Schengen Visa (France, Italy, Switzerland)","country":"Schengen","region":"Europe","visa_type":"Tourist",
     "price":12500,"summary":"European tourist visa covering 27 countries under Schengen area.",
     "features":"Appointment booking,Itinerary creation,Travel insurance guidance"},
    {"visa_code":"V04","name":"Thailand e-Visa Support","country":"Thailand","region":"Asia","visa_type":"Tourist",
     "price":2800,"summary":"Short vacation visa assistance for Thailand travellers.",
     "features":"Online form submission,Document check,Express processing"},
    {"visa_code":"V05","name":"Singapore Tourist Visa","country":"Singapore","region":"Asia","visa_type":"Tourist",
     "price":3200,"summary":"Visa support for family & leisure trips to Singapore.",
     "features":"Submission support,Checklist preparation,Optional itinerary planning"},

    {"visa_code":"V10","name":"USA Business Visa (B1/B2 Guidance)","country":"USA","region":"USACanada","visa_type":"Business",
     "price":15999,"summary":"Support for meetings, conferences & corporate travel to the US.",
     "features":"DS-160 guidance,Interview preparation,Appointment support"},
    {"visa_code":"V11","name":"UK Business Visa","country":"United Kingdom","region":"Europe","visa_type":"Business",
     "price":14200,"summary":"Short-term UK business visit for meetings & official work.",
     "features":"Document review,Invitation letter templates,Biometrics support"},

    {"visa_code":"V20","name":"Canada Study Visa","country":"Canada","region":"USACanada","visa_type":"Student",
     "price":18999,"summary":"Assistance to study in Canada with full SOP & documentation help.",
     "features":"University application,SOP drafting,Biometrics guidance"},
    {"visa_code":"V21","name":"UK Student Visa (Tier 4)","country":"United Kingdom","region":"Europe","visa_type":"Student",
     "price":17499,"summary":"Support for study programs across UK universities.",
     "features":"CAS support,SOP writing,Financial proof guidance"},

    {"visa_code":"V30","name":"Japan Skilled Worker Visa Guidance","country":"Japan","region":"Asia","visa_type":"Work",
     "price":22999,"summary":"Visa guidance for Japan employment categories under Specified Skills.",
     "features":"Translations support,Document checklist,Embassy filing guidance"},
    {"visa_code":"V31","name":"Germany Work Visa","country":"Germany","region":"Europe","visa_type":"Work",
     "price":24999,"summary":"Work visa support for skilled roles in Germany.",
     "features":"Document preparation,Blocked account help,Interview tips"},
]

for v in visa_data:
    Visa.objects.get_or_create(
        visa_code=v["visa_code"],
        defaults=v
    )

print("✔ Visa data added!")
