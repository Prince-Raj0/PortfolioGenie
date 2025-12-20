from django import forms
from django.contrib.auth.models import User

class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']

# List of common countries for the dropdown
COUNTRY_CHOICES = [
    ('', 'Select Country...'),
    ('US', 'United States'),
    ('IN', 'India'),
    ('GB', 'United Kingdom'),
    ('CA', 'Canada'),
    ('AU', 'Australia'),
    ('DE', 'Germany'),
    ('FR', 'France'),
    ('JP', 'Japan'),
    ('CN', 'China'),
    ('BR', 'Brazil'),
    ('NG', 'Nigeria'),
    ('ZA', 'South Africa'),
    ('Other', 'Other')
]

class PortfolioForm(forms.Form):
    # --- Personal Info ---
    full_name = forms.CharField(
        max_length=100, 
        required=False, # Changed to False to allow dynamic hiding
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'John Doe'})
    )
    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'john@example.com'})
    )
    phone = forms.CharField(
        max_length=20, 
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'type': 'tel', 'placeholder': '+1 234 567 890'})
    )
    nationality = forms.ChoiceField(
        choices=COUNTRY_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    address = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'City, Country'})
    )
    dob = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'})
    )
    
    about = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Tell us about yourself...'})
    )

    # --- Social Links ---
    linkedin = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'URL or NA'}))
    github = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'URL or NA'}))
    portfolio = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your other website or NA'}))
    twitter = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'URL or NA'}))
    instagram = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'URL or NA'}))
    behance = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'URL or NA'}))
    dribbble = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'URL or NA'}))

    # --- Education ---
    degree = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    field_of_study = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    institution = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    graduation_year = forms.IntegerField(required=False, widget=forms.NumberInput(attrs={'class': 'form-control', 'min': '1950', 'max': '2030'}))
    gpa = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 3.8 or NA'}))

    # --- Experience ---
    job_title = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    company = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    employment_dates = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Jan 2020 - Present'}))
    responsibilities = forms.CharField(required=False, widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3}))

    job_title_1 = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter NA if none'}))
    company_1 = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter NA if none'}))
    employment_dates_1 = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter NA if none'}))
    responsibilities_1 = forms.CharField(required=False, widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter NA if none'}))

    # --- Skills ---
    technical_skills = forms.CharField(required=False, widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Python, Django, HTML...'}))
    soft_skills = forms.CharField(required=False, widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3}))

    # --- Projects ---
    project_title = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    project_description = forms.CharField(required=False, widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3}))
    technologies_used = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    project_url = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'URL or NA'}))

    # --- Gallery ---
    gallery_img_1 = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Image URL'}))
    gallery_img_2 = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Image URL or NA'}))
    gallery_img_3 = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Image URL or NA'}))
    gallery_img_4 = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Image URL or NA'}))