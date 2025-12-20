from django.utils.crypto import get_random_string
from django.shortcuts import render, redirect, get_object_or_404
from .models import UserPortfolio, Category, PortfolioTemplate
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
import random
from django.contrib.auth.decorators import login_required
import re
from .forms import UserUpdateForm, PortfolioForm
import uuid
from django.template import Template, Context
from django.http import HttpResponse
import zipfile
import io
import json
import datetime

def index(request):
    # Fetch the 3 newest templates to display on the home page
    # order_by('-id') means "descending order of ID" (newest first)
    latest_templates = PortfolioTemplate.objects.order_by('-id')[:3]

    context = {
        'latest_templates': latest_templates
    }
    return render(request, 'index.html', context)

def about(request):
    return render(request, 'about.html', {})

def contact(request):
    return render(request, 'contact.html', {})

@login_required
def profile(request):
    # 1. Update Profile Logic
    if request.method == 'POST' and 'update_profile' in request.POST:
        u_form = UserUpdateForm(request.POST, instance=request.user)
        if u_form.is_valid():
            u_form.save()
            messages.success(request, 'Your profile has been updated!')
            return redirect('profile')
    else:
        u_form = UserUpdateForm(instance=request.user)

    # 2. Check for Portfolio
    # We use UserPortfolio now
    user_portfolio = UserPortfolio.objects.filter(user=request.user).first()

    context = {
        'u_form': u_form,
        'user_resume': user_portfolio # Variable name kept similar for compatibility
    }
    return render(request, 'profile.html', context)

@login_required
def resume_view(request):
    try:
        portfolio = UserPortfolio.objects.filter(user=request.user).first()
        if portfolio:
            return redirect('resume', unique_identifier=portfolio.unique_identifier)
        else:
            messages.warning(request, "You need to build a portfolio first!")
            return redirect('builder')
    except Exception:
        return redirect('builder')

@login_required
def builder(request):
    # 1. Get User Portfolio
    portfolio, created = UserPortfolio.objects.get_or_create(user=request.user)

    # 2. Handle Template Selection
    template_id = request.GET.get('template_id')
    if template_id:
        try:
            selected_template = PortfolioTemplate.objects.get(id=template_id)
            portfolio.template = selected_template
            portfolio.save()
        except PortfolioTemplate.DoesNotExist:
            pass

    # 3. SAFETY CHECK: Redirect if no template is selected
    if not portfolio.template:
        messages.warning(request, "Please choose a template to start building.")
        return redirect('select_template')

    # 4. JSON PARSING
    template_config = portfolio.template.active_fields
    if isinstance(template_config, str):
        try:
            template_config = json.loads(template_config)
        except ValueError:
            template_config = {}

    # 5. Handle Form
    if request.method == 'POST':
        form = PortfolioForm(request.POST)
        if form.is_valid():
            current_data = portfolio.data or {}

            # --- FIX: Convert Date objects to Strings for JSON ---
            clean_data = {}
            for k, v in form.cleaned_data.items():
                if v != 'NA': # Skip 'NA' values
                    if isinstance(v, datetime.date):
                        # Convert date to "YYYY-MM-DD" string
                        clean_data[k] = v.strftime('%Y-%m-%d')
                    else:
                        clean_data[k] = v

            current_data.update(clean_data)
            portfolio.data = current_data
            portfolio.save()

            messages.success(request, 'Portfolio saved successfully!')
            return redirect('resume', unique_identifier=portfolio.unique_identifier)
        else:
            messages.error(request, 'Please check the form for errors.')
    else:
        form = PortfolioForm(initial=portfolio.data)

    context = {
        'form': form,
        'template_config': template_config,
        'current_template': portfolio.template
    }
    return render(request, 'builder.html', context)


# select_template to handle SEARCH
@login_required
def select_template(request):
    query = request.GET.get('q') # Get search term

    if query:
        # Filter by category name (case-insensitive)
        categories = Category.objects.filter(name__icontains=query).prefetch_related('templates')
    else:
        categories = Category.objects.prefetch_related('templates').all()

    return render(request, 'select_template.html', {'categories': categories})

# resume
def resume(request, unique_identifier):
    # 1. Fetch the User's Portfolio
    portfolio = get_object_or_404(UserPortfolio, unique_identifier=unique_identifier)
    data = portfolio.data

    # 2. Process Lists (Split textareas by newline)
    # This helper allows users to type bullet points in the form
    def split_lines(key):
        return data.get(key, '').split('\n') if data.get(key) else []

    context = {
        'personal_info': data, # This allows {{ personal_info.full_name }}
        'responsibilities_list': split_lines('responsibilities'),
        'responsibilities_list_1': split_lines('responsibilities_1'),
        'responsibilities_list_2': split_lines('responsibilities_2'),
        'technical_skills_list': split_lines('technical_skills'),
        'soft_skills_list': split_lines('soft_skills'),
        'projects_list': [ # Helper if you want to loop through projects
            {'title': data.get('project_title'), 'desc': data.get('project_description'), 'tech': data.get('technologies_used'), 'url': data.get('project_url')},
            {'title': data.get('project_title_1'), 'desc': data.get('project_description_1'), 'tech': data.get('technologies_used_1'), 'url': data.get('project_url_1')},
            {'title': data.get('project_title_2'), 'desc': data.get('project_description_2'), 'tech': data.get('technologies_used_2'), 'url': data.get('project_url_2')},
        ]
    }

    # 3. DYNAMIC RENDERING ENGINE
    # This checks if a template is selected and the file actually exists
    if portfolio.template and portfolio.template.html_file:
        try:
            # Read the HTML content from the uploaded file
            with portfolio.template.html_file.open('r') as f:
                template_content = f.read()
                # Ensure compatibility (decode bytes to string if needed)
                if isinstance(template_content, bytes):
                    template_content = template_content.decode('utf-8')

            # Create a Django Template object from the string
            t = Template(template_content)
            # Create a Context object with the user's data
            c = Context(context)
            # Return the rendered HTML
            return HttpResponse(t.render(c))

        except FileNotFoundError:
            # Fallback if the file is missing
            pass
        except Exception as e:
            return HttpResponse(f"Error rendering portfolio: {e}")

    # --- FALLBACK (Old Logic) ---
    # If no template is selected, we fall back to the default hardcoded views
    if data.get('gallery_img_1'):
        return render(request, 'portfolio_photo.html', context)

    return render(request, 'resume.html', context)

# Preview View
def preview_template(request, template_id):
    template_obj = get_object_or_404(PortfolioTemplate, id=template_id)

    # Dummy Data for Preview
    dummy_data = {
        'personal_info': {
            'full_name': 'Mayank Panday',
            'job_title': 'Creative Developer',
            'email': 'alex@example.com',
            'phone': '+1 234 567 890',
            'about': 'I am a passionate developer creating digital experiences.',
            'linkedin': '#', 'github': '#',
            'gallery_img_1': 'https://picsum.photos/800/600?random=1',
            'gallery_img_2': 'https://picsum.photos/800/600?random=2',
        },
        'responsibilities_list': ['Built scalable web apps', 'Led a team of 5 designers'],
        'technical_skills_list': ['Python', 'Django', 'HTML/CSS', 'JavaScript'],
        'soft_skills_list': ['Communication', 'Problem Solving'],
    }

    try:
        # Read the uploaded HTML file
        with template_obj.html_file.open('r') as f:
            html_content = f.read()
            if isinstance(html_content, bytes):
                html_content = html_content.decode('utf-8')

        # Render it manually with dummy data
        django_template = Template(html_content)
        context = Context(dummy_data)
        return HttpResponse(django_template.render(context))

    except Exception as e:
        return HttpResponse(f"Error loading preview: {e}")

@login_required
def download_portfolio(request):
    portfolio = UserPortfolio.objects.filter(user=request.user).first()
    if not portfolio:
        messages.error(request, "Create a portfolio first!")
        return redirect('builder')

    # Prepare Data
    data = portfolio.data
    def split_lines(key): return data.get(key, '').split('\n') if data.get(key) else []

    context_dict = {
        'personal_info': data,
        'responsibilities_list': split_lines('responsibilities'),
        'technical_skills_list': split_lines('technical_skills'),
        # Add other lists as needed...
    }

    try:
        # Read HTML
        with portfolio.template.html_file.open('r') as f:
            html_content = f.read()
            if isinstance(html_content, bytes): html_content = html_content.decode('utf-8')

        # Render
        t = Template(html_content)
        c = Context(context_dict)
        final_html = t.render(c)

        # Zip
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, 'w') as zip_file:
            zip_file.writestr('index.html', final_html)

        buffer.seek(0)
        response = HttpResponse(buffer, content_type='application/zip')
        response['Content-Disposition'] = f'attachment; filename="portfolio_{request.user.username}.zip"'
        return response

    except Exception as e:
        messages.error(request, f"Error: {e}")
        return redirect('profile')

# --- HELPER FUNCTION FOR OTP (Unchanged) ---
def generate_otp():
    return str(random.randint(100000, 999999))

# --- SIGN UP VIEW (Unchanged) ---
def signup_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # Checks...
        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect('signup')
        if len(password) < 8:
            messages.error(request, "Password must be at least 8 characters long.")
            return redirect('signup')
        if not re.search(r"\d", password):
            messages.error(request, "Password must contain at least one number.")
            return redirect('signup')
        if not re.search(r"[A-Z]", password):
            messages.error(request, "Password must contain at least one uppercase letter.")
            return redirect('signup')
        if not re.search(r"[a-z]", password):
            messages.error(request, "Password must contain at least one lowercase letter.")
            return redirect('signup')
        if not re.search(r"[^a-zA-Z0-9]", password):
            messages.error(request, "Password must contain at least one special character.")
            return redirect('signup')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered. Please Login.")
            return redirect('login')

        otp = generate_otp()
        request.session['signup_data'] = {
            'username': email.split('@')[0],
            'email': email,
            'password': password,
            'full_name': full_name
        }
        request.session['signup_otp'] = otp

        subject = 'Verify your Account - PortfolioGenie'
        message = f"Hi {full_name},\n\nYour OTP is: {otp}"

        send_mail(subject, message, settings.EMAIL_HOST_USER, [email], fail_silently=False)
        return redirect('verify_otp')

    return render(request, 'signup.html')

# --- VERIFY OTP VIEW (Unchanged) ---
def verify_otp(request):
    if 'signup_otp' not in request.session:
        return redirect('signup')

    if request.method == 'POST':
        entered_otp = request.POST.get('otp')
        generated_otp = request.session.get('signup_otp')
        user_data = request.session.get('signup_data')

        if entered_otp == generated_otp:
            user = User.objects.create_user(
                username=user_data['username'],
                email=user_data['email'],
                password=user_data['password']
            )
            user.first_name = user_data['full_name']
            user.save()
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')
            del request.session['signup_otp']
            del request.session['signup_data']
            messages.success(request, "Account created successfully!")
            return redirect('home')
        else:
            messages.error(request, "Invalid OTP. Please try again.")

    return render(request, 'verify_otp.html')

# --- SIGN IN VIEW (Unchanged) ---
def signin_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user_obj = User.objects.get(email=email)
            username = user_obj.username
        except User.DoesNotExist:
            messages.error(request, "No account found with this email.")
            return redirect('login')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Logged in successfully!")
            return redirect('home')
        else:
            messages.error(request, "Invalid password. Please try again.")
            return redirect('login')

    return render(request, 'login.html')

# --- LOGOUT VIEW (Unchanged) ---
def logout_view(request):
    logout(request)
    return redirect('home')