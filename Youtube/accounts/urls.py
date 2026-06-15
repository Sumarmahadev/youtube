from django.urls import path
from django.contrib.auth import views as auth_views
from accounts import views   # ✅ Added this

app_name = "accounts"

urlpatterns = [   # ✅ Correct spelling
    path("register/", views.Registerview.as_view(), name="register"),  # ✅ fixed name
    path("login/", auth_views.LoginView.as_view(
        template_name="accounts/login.html",
        redirect_authenticated_user=True,
    ), name='login'),

    path("logout/", auth_views.LogoutView.as_view(), name="logout"),  # ✅ fixed LogoutView
]
