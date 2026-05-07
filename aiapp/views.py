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
from django.shortcuts import render
from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
import re
from .models import registration
import uuid
from django.conf import settings
from django.core.mail import send_mail
from django.utils.timezone import now
from .models import registration, PasswordReset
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

        #if User.objects.filter(email=email).exists():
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

    if request.method == "POST":

        email = request.POST.get("email")

        print("Entered Email:", email)

        user = registration.objects.filter(
            email=email
        ).first()

        print("User Found:", user)

        if not user:

            print("User NOT found")

            return render(
                request,
                "aiapp/error.html",
                {
                    "error": "This email is not registered"
                }
            )

        token = str(uuid.uuid4())

        PasswordReset.objects.create(
            user=user,
            token=token
        )

        reset_link = (
            f"http://127.0.0.1:8000/reset-password/{token}/"
        )

        print("Reset Link:", reset_link)

        send_mail(
            "Reset Your Password",

            f"Click the link below:\n{reset_link}",

            settings.EMAIL_HOST_USER,

            [email],

            fail_silently=False,
        )

        print("Email Sent Successfully")

        return render(
            request,
            "aiapp/forgotpass.html",
            {
                "message":
                "Reset link sent to your email"
            }
        )

    return render(
        request,
        "aiapp/forgotpass.html"
    )


def reset_password(request, token):

    reset = PasswordReset.objects.filter(
        token=token
    ).first()

    if not reset:

        return render(
            request,
            "aiapp/error.html",
            {
                "error":
                "Invalid or expired link"
            }
        )

    if request.method == "POST":

        password = request.POST.get("password")

        confirm = request.POST.get(
            "confirm_password"
        )

        if password != confirm:

            return render(
                request,
                "aiapp/reset_password.html",
                {
                    "error":
                    "Passwords do not match"
                }
            )

        user = reset.user

        user.password = password

        user.save()

        reset.delete()

        return redirect('login')

    return render(
        request,
        "aiapp/reset_password.html"
    )
def menu_dashboard(request):
    return render(request,'aiapp/menu_dashboard.html')

def detect_mood(text):

    text = text.lower()

    words = re.findall(r'\b\w+\b', text)

    happy_words = {
        "happy",
        "joy",
        "joyful",
        "excited",
        "great",
        "good",
        "awesome",
        "amazing",
        "love",
        "fun",
        "better",
        "smile",
        "fantastic",
        "peaceful",
        "nice"
    }

    sad_words = {
        "sad",
        "lonely",
        "depressed",
        "cry",
        "crying",
        "hurt",
        "pain",
        "upset",
        "stress",
        "anxiety",
        "tired",
        "alone",
        "bored",
        "dying",
        "empty",
        "hopeless",
        "broken",
        "bad"
    }

    happy_score = 0
    sad_score = 0

    for word in words:

        if word in happy_words:
            happy_score += 1

        if word in sad_words:
            sad_score += 1

    if happy_score > sad_score:
        return "Happy 😊"

    elif sad_score > happy_score:
        return "Sad 😔"

    else:
        return "Neutral 😐"


@login_required
def check_in(request):

    today = now().date()

    chatbot_response = ""

    detected_mood = ""

    if request.method == "GET":

        return render(
            request,
            "aiapp/check_in.html"
        )

    if request.method == "POST":

        note = request.POST.get("note")

        if not note:

            return render(
                request,
                "aiapp/check_in.html",
                {
                    "error": "Please enter your feelings"
                }
            )

        # AUTO DETECT MOOD FROM TEXT
        mood = detect_mood(note)

        detected_mood = mood

        # SAVE ONLY ONE CHECK-IN PER DAY
        if not CheckIn.objects.filter(
            user=request.user,
            date=today
        ).exists():

            CheckIn.objects.create(
                user=request.user,
                mood=mood,
                date=today
            )

        # HAPPY RESPONSE
        if mood == "Happy 😊":

            chatbot_response = ("Yayyy! 🎉 I'm happy you're feeling positive 😊")

        elif mood == "Sad 😔":
            chatbot_response = ("It’s okay to feel this way 💙 "  "I’m here with you.")
        else:
                chatbot_response = ("I'm listening 🙂 Tell me more.")
        return render(
            request,
            "aiapp/check_in.html",
            {
                "response": chatbot_response,
                "detected_mood": detected_mood
            }
        )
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
