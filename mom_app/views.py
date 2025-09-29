from django.shortcuts import render, redirect
from django.template.loader import get_template
from django.contrib.auth import authenticate, login, logout
from .models import MoM, User
from django.contrib.auth.decorators import login_required

# Login view
def login_view(request):
    error = None
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("/")  # redirect to home/dashboard
        else:
            error = "Invalid username or password"
    return render(request, "login.html", {"error": error})

#def signup_view(request):
#    error = None
#    if request.method == "POST":
       # username = request.POST.get("username")
        #email = request.POST.get("email")
        #password1 = request.POST.get("password1")
        #password2 = request.POST.get("password2")

       # if password1 != password2:
            #error = "Passwords do not match!"
      #  elif User.objects.filter(username=username).exists():
      #      error = "Username already taken!"
       # else:
        #    user = User.objects.create_user(username=username, email=email, password=password1)
         #   login(request, user)
          #  return redirect("/")  # redirect after signup

    #return render(request, "signup.html", {"error": error})
   
def signup_view(request):
    error = None
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")
        role = request.POST.get("role")  # ✅ get role from form

        if password1 != password2:
            error = "Passwords do not match."
        elif User.objects.filter(username=username).exists():
            error = "Username already exists."
        else:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1,
                role=role  # ✅ save role to database
            )
            login(request, user)  # auto login after signup
            return redirect("mom_list")

    return render(request, "signup.html", {"error": error})


# Logout view
def logout_view(request):
    logout(request)
    return redirect('login')

# MoM list view with role-based visibility
@login_required
def mom_list(request):
    user_role_order = {
        'faculty': 1,
        'course_coordinator': 2,
        'module_coordinator': 3,
        'pac': 4,
        'dfb': 5,
        'cdc': 6
    }
    moms = MoM.objects.all()
    current_level = user_role_order[request.user.role]
    moms = MoM.objects.filter(
        created_by__role__in=[role for role, order in user_role_order.items() if order <= current_level]
    ).order_by('-date')
    return render(request, 'mom_list.html', {'moms': moms})

# MoM create view
@login_required
def mom_create(request):
    if request.method == "POST":
        subject = request.POST['subject']
        agenda = request.POST['agenda']
        discussion = request.POST['discussion']
        action_items = request.POST['action_items']
        MoM.objects.create(
            subject=subject,
            agenda=agenda,
            discussion=discussion,
            action_items=action_items,
            created_by=request.user
        )
        return redirect('mom_list')
    return render(request, 'mom_create.html')


