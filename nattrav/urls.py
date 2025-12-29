from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),
    path('base/', views.base, name='base'),
    path('other/', views.other, name='other'),
    path('offers/', views.offers, name='offers'),
    path('support/', views.support, name='support'),

    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),

    path('train_book/', views.train_list, name='train_book'),
    path('book-train/<str:train_id>/', views.train_booking_form, name='train_booking_form'),
    path('train/success/<str:booking_id>/', views.train_booking_success, name='train_booking_success'),

    path("bus_booking/", views.bus_list, name="bus_booking"),
    path("book-bus/<str:bus_id>/", views.bus_booking_form, name="bus_booking_form"),
    path("bus/success/<str:booking_id>/", views.bus_booking_success, name="bus_booking_success"),

    path("flight_booking/", views.flight_list, name="flight_booking"),
    path("book-flight/<str:flight_id>/", views.flight_booking_form, name="flight_booking_form"),
    path("booking/flight/success/<str:booking_id>/", views.flight_booking_success, name="flight_booking_success"),

    path("ship_booking/", views.ship_list, name="ship_booking"),
    path("book-ship/", views.ship_booking_form, name="ship_booking_form"),
    path("ship-success/<str:booking_id>/", views.ship_booking_success, name="ship_booking_success"),

    path("taxi_booking/", views.taxi_list, name="taxi_booking"),
    path("book-taxi/<str:taxi_id>/", views.taxi_booking_form, name="taxi_booking_form"),
    path("taxi/success/<str:booking_id>/", views.taxi_booking_success, name="taxi_booking_success"),

    path("hotels/", views.hotel_list, name="hotels"),
    path("hotels/<str:hotel_id>/booking/", views.hotel_booking_form, name="hotel_booking_form"),
    path("hotels/booking/success/<str:booking_id>/", views.hotel_booking_success, name="hotel_booking_success"),

    path("holiday/", views.holiday_list, name="holiday"),
    path("holiday/booking/", views.package_booking_form, name="package_booking_form"),
    path("holiday/booking/success/<str:booking_id>/", views.package_booking_success, name="package_booking_success"),

    path("visa/", views.visa_list, name="visa"),
    path("visa/book/", views.visa_booking_form, name="visa_book"),
    path("visa/success/<str:booking_id>/", views.visa_booking_success, name="visa_booking_success"),

    path("tours/", views.tour_list, name="tours"),
    path("tours/book/", views.tour_booking_form, name="tour_book"),
    path("tours/success/<str:booking_id>/", views.tour_booking_success, name="tour_booking_success"),

    path("guides/", views.guide_list, name="guides"),
    path("guides/book/", views.guide_booking_form, name="guide_book"),
    path("guides/success/<str:booking_id>/", views.guide_booking_success, name="guide_booking_success"),

    path('bookings/', views.bookings_view, name='bookings'),

    path("delete/<str:booking_type>/<str:booking_id>/", views.delete_booking, name="delete_booking"),

    path("admin-panel/", views.admin_dashboard, name="admin_dashboard"),
]
