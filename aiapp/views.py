from django.shortcuts import render
from .models import registration
from django.shortcuts import redirect
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib.auth import logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.utils.timezone import now
from .models import CheckIn
from .models import MeditationMode


# 🔹 Landing / Home Page (Get Started)
def home_view(request):
    return render(request, 'aiapp/home.html')


# 🔹 Login Page
def login_view(request):
    # If already logged in → go to dashboard
    if request.user.is_authenticated:
        return redirect('menu_dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('menu_dashboard')
        else:
            return render(request, 'aiapp/login.html', {
                'error': 'Invalid username or password'
            })

    # GET request → show login page
    return render(request, 'aiapp/login.html')


@login_required(login_url='login')
def menu_dashboard(request):
    return render(request, 'aiapp/dashboard.html')

# 🔹 Logout
def logout_view(request):
    logout(request)
    return redirect('home')   # 👈 redirect to Get Started page



def register_view(request):
    # If user is already logged in → go to dashboard
    if request.user.is_authenticated:
        return redirect('menu_dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        # 🔹 Validation
        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect('register')

        # 🔹 Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )
        user.save()

        # 🔹 Success → redirect to login
        messages.success(request, "Registration successful. Please login.")
        return redirect('login')

    # GET request → show register page
    return render(request, 'aiapp/register.html')

def forgotpass(request):
    return render(request,'aiapp/forgotpass.html')
def menu_dashboard(request):
    return render(request,'aiapp/menu_dashboard.html')

@login_required
def check_in(request):
    today = now().date()

    # GET request → show page
    if request.method == "GET":
        return render(request, "aiapp/check_in.html")

    # POST request → save check-in
    if request.method == "POST":
        mood = request.POST.get("mood")

        if not mood:
            return render(request, "aiapp/check_in.html", {
                "error": "Please select a mood"
            })

        # prevent duplicate check-in per day
        if CheckIn.objects.filter(user=request.user, date=today).exists():
            return render(request, "aiapp/check_in.html", {
                "error": "You already checked in today"
            })

        CheckIn.objects.create(
            user=request.user,
            mood=mood,
            date=today
        )

        return redirect("dashboard")   # ✅ RETURN RESPONSE



def dailyguide(request):
    modes = MeditationMode.objects.filter(is_active=True)
    return render(request, 'aiapp/dailyguide.html', {
        'modes': modes
    })

def terapist(request):
    return render(request,'aiapp/terapist.html')
def accessibility(request):
    return render(request,'aiapp/accessibility.html')
def emotion(request):
    return render(request,'aiapp/emotion.html')
def medical_availability(request):
    return render(request,'aiapp/medical_availability.html')
def resource_recognition(request):
    return render(request,'aiapp/resource_recognition.html')
def happy_view(request):
    return render(request,'aiapp/happy.html')
def sad_view(request):
    return render(request,'aiapp/sad.html')
def neutral_view(request):
    return render(request,'aiapp/neutral.html')
def index_view(request):
    return render(request,'aiapp/index.html')
def cdnlines(request):
    return render(request,'aiapp/cdnlines.html')
