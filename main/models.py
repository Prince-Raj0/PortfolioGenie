from django.db import models
from django.contrib.auth.models import User
from django.utils.crypto import get_random_string

# 1. CATEGORY (e.g., "Developer", "Photographer", "Designer")
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, help_text="URL friendly name (e.g. 'sde', 'photo')")
    cover_image = models.ImageField(upload_to='category_covers/', blank=True, null=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

# 2. TEMPLATE (e.g., "Modern Dark SDE", "Minimalist Gallery")
class PortfolioTemplate(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='templates')
    
    # The HTML file you upload (e.g., "sde_dark.html")
    html_file = models.FileField(upload_to='portfolio_templates/')
    
    # The preview card shown to users
    preview_image = models.ImageField(upload_to='template_previews/')
    
    # CONFIGURATION: Controlled from Admin Panel
    # Example: {"show_github": true, "show_gallery": false, "show_experience": true}
    # This tells the builder which inputs to show for this specific design.
    active_fields = models.JSONField(default=dict, help_text="JSON config for form fields")

    def __str__(self):
        return f"{self.name} ({self.category.name})"

# 3. USER PORTFOLIO (Stores the actual user data)
class UserPortfolio(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    # Link to the specific design they chose
    template = models.ForeignKey(PortfolioTemplate, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Unique Link ID
    unique_identifier = models.CharField(max_length=10, unique=True, blank=True)
    
    # DYNAMIC DATA STORAGE
    # Instead of hardcoded columns like 'github', 'linkedin', we store everything here.
    # Example: {"full_name": "John", "skills": "Python", "gallery_images": ["url1", "url2"]}
    data = models.JSONField(default=dict, blank=True)

    def save(self, *args, **kwargs):
        if not self.unique_identifier:
            self.unique_identifier = get_random_string(length=10)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username}'s Portfolio"