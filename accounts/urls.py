from django.urls import path
from accounts import views

urlpatterns=[
    path('',views.registration,name="registration"),
    path('login',views.user_login,name="login"),
    path('home',views.home,name='home'),
    path('logout',views.user_logout,name="logout"),
    path('profile',views.user_profile,name="profile"),
    path('update',views.update,name="update"),
    path('realtorreg',views.realtorregister,name="realtorreg"),
    path('dashboard',views.dashboard,name="dashboard"),
    path('realtordetail',views.realtor_detail, name='realtordetail'),
    path('enquiry',views.enquiry_form,name="enquiry"),
]
