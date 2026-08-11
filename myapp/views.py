from django.shortcuts import render,HttpResponse
from .models import Flight, Booking
from django.shortcuts import get_object_or_404, redirect
from django.shortcuts import redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.

def index(request):
    return render(request, 'index.html')

def aboutus(request):
    return render(request, 'aboutus.html')

def airport(request):
    return render(request, 'airport.html')

def base(request):
    return render(request, 'base.html')

def Contact(request):
    return render(request, 'Contact.html')

def Dine(request):
    return render(request, 'Dine.html')

def domestic_arr(request):
    return render(request, 'domestic_arr.html')

def domestic_dep(request):
    return render(request, 'domestic_dep.html')

def facility(request):
    return render(request, 'facility.html')

def flightinfo(request):
    return render(request, 'flightinfo.html')

def guide(request):
    return render(request, 'guide.html')

def international_arr(request):
    return render(request, 'international_arr.html')

def international_dep(request):
    return render(request, 'international_dep.html')

# def login_page(request):
#     return render(request,'login_page.html')

def Privacy_notice(request):
    return render(request, 'Privacy_notice.html')

def register(request):
    return render(request, 'register.html')

def Relax(request):
    return render(request, 'Relax.html')

def result(request):
    return render(request, 'result.html')

def shop(request):
    return render(request, 'shop.html')

def terminal(request):
    return render(request, 'terminal.html')

def travelguide(request):
    return render(request, 'travelguide.html')

# # Register view

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')

        # Basic validations
        if not username or not email or not password1 or not password2:
            messages.error(request, "All fields are required.")
            return redirect('register')

        if password1 != password2:
            messages.error(request, "Passwords do not match.")
            return redirect('register')

        if len(password1) < 6:
            messages.error(request, "Password must be at least 6 characters long.")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect('register')

        # Create user
        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()
        messages.success(request, "Account created successfully. Please log in.")
        return redirect('login')

    return render(request, 'register.html')




# def register_view(request):
#     if request.method == 'POST':
#         username = request.POST['username']
#         email = request.POST['email']
#         password1 = request.POST['password1']
#         password2 = request.POST['password2']

#         # Basic validation
#         if password1 != password2:
#             messages.error(request, "Passwords do not match.")
#             return redirect('register')

#         if User.objects.filter(username=username).exists():
#             messages.error(request, "Username already exists.")
#             return redirect('register')

#         if User.objects.filter(email=email).exists():
#             messages.error(request, "Email already registered.")
#             return redirect('register')

#         # Create user
#         user = User.objects.create_user(username=username, email=email, password=password1)
#         user.save()
#         messages.success(request, "Account created successfully. Please log in.")
#         return redirect('login')

#     return render(request, 'register.html')


# Login view
# def login_view(request):
#     if request.method == 'POST':
#         username_or_email = request.POST['email']  # Assuming email input for login
#         password = request.POST['password']

#         # Try to authenticate with username or email
#         # First, find username by email
#         try:
#             user_obj = User.objects.get(email=username_or_email)
#             username = user_obj.username
#         except User.DoesNotExist:
#             username = username_or_email  # assume it's username if email not found

#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             login(request, user)
#             return redirect('dashboard')  # redirect to dashboard or home
#         else:
#             messages.error(request, "Invalid email or password.")
#             return redirect('login')

#     return render(request, 'login.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
       
        # username_or_email = request.POST['username']
        # password = request.POST['password']

        # try:
        #     user_obj = User.objects.get(email=username_or_email)
        #     username = user_obj.username
        # except User.DoesNotExist:
        #     username = username_or_email

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid email or password.")
            return redirect('login')

    return render(request, 'login.html')



# Logout view
def logout_view(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def dashboard(request):
    return render(request, 'dashboard.html')

@login_required
def search_flights(request):
    return render(request, 'search.html')

@login_required
def search_results(request):
    origin = request.GET.get('origin')
    destination = request.GET.get('destination')
    date = request.GET.get('date')

    flights = Flight.objects.filter(
        origin__icontains=origin,
        destination__icontains=destination,
        date=date
    )

    return render(request, 'search_results.html', {'flights': flights})

@login_required
def book_flight(request, flight_id):
    flight = get_object_or_404(Flight, id=flight_id)
    if request.method == 'POST':
        passenger_name = request.POST.get('passenger_name')
        passport_number = request.POST.get('passport_number')

        Booking.objects.create(
            user=request.user,
            flight=flight,
            passenger_name=passenger_name,
            passport_number=passport_number
        )
        return redirect('my_bookings')

    return render(request, 'book.html', {'flight': flight})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'my_bookings.html', {'bookings': bookings})

@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    if request.method == 'POST':
        booking.delete()
        return redirect('my_bookings')
    return render(request, 'cancel_booking.html', {'booking': booking})  # Optional confirmation page



