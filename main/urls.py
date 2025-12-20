from django.urls import path
from main import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('profile/', views.profile, name='profile'),
    path('view-resume/', views.resume_view, name='resume_view'),
    path('select-template/', views.select_template, name='select_template'),
    path('builder/', views.builder, name='builder'),
    path('resume/<str:unique_identifier>/', views.resume, name='resume'),
    path('preview/<int:template_id>/', views.preview_template, name='preview_template'),
    path('download-portfolio/', views.download_portfolio, name='download_portfolio'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.signin_view, name='login'),
    path('verify-otp/', views.verify_otp, name='verify_otp'),
    path('logout/', views.logout_view, name='logout'),
    path('password-reset/',
         auth_views.PasswordResetView.as_view(template_name='password_reset.html'),
         name='password_reset'),

    path('password-reset/done/',
         auth_views.PasswordResetDoneView.as_view(template_name='password_reset_done.html'),
         name='password_reset_done'),

    path('password-reset-confirm/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html'),
         name='password_reset_confirm'),

    path('password-reset-complete/',
         auth_views.PasswordResetCompleteView.as_view(template_name='password_reset_complete.html'),
         name='password_reset_complete'),
]
