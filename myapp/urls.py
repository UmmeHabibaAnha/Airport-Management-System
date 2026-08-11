from django.urls import path
from . import views
urlpatterns = [
   
    path('', views.index, name='index'),
    path('aboutus/', views.aboutus, name='aboutus'),
    path('airport/', views.airport, name='airport'),
    path('base/', views.base, name='base'),
    path('Contact/', views.Contact, name='Contact'),
    path('Dine/', views.Dine, name='Dine'),
    path('relax/', views.Relax, name='Relax'),
    path('shop/', views.shop, name='shop'),
    path('facility/', views.facility, name='facility'),
    path('terminal/', views.terminal, name='terminal'),
    path('guide/', views.guide, name='guide'),
    path('travelguide/', views.travelguide, name='travelguide'),
    path('domestic-arr/', views.domestic_arr, name='domestic_arr'),
    path('domestic-dep/', views.domestic_dep, name='domestic_dep'),
    path('international-arr/', views.international_arr, name='international_arr'),
    path('international-dep/', views.international_dep, name='international_dep'),
    path('flightinfo/', views.flightinfo, name='flightinfo'),
    # path('login/', views.login_page, name='login'),
    path('register/', views.register_view, name='register'),
    path('privacy-notice/', views.Privacy_notice, name='Privacy_notice'),
    path('result/', views.result, name='result'),
     path('dashboard/', views.dashboard, name='dashboard'),
    path('search/', views.search_flights, name='search'),
    path('search_results/', views.search_results, name='search_results'),
    path('book/<int:flight_id>/', views.book_flight, name='book'),
    path('my_bookings/', views.my_bookings, name='my_bookings'),
    path('cancel_booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
    path('logout/', views.logout_view, name='logout'),
    path('login/', views.login_view, name='login')




]
