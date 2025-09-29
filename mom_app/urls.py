from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),              # login page
    #path('logout/', views.logout_view, name='logout'),     # logout
    path('moms/', views.mom_list, name='mom_list'),        # MoM list
    path('moms/create/', views.mom_create, name='mom_create'),
    path("login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("signup/", views.signup_view, name="signup"),  # create Mom.

]


