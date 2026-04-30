"""
URL configuration for freelance_market project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from market_place.views import *
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required 
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home_fun,name='home'),
    path('about/',about_fun,name='about'),
    path('search_result',search,name='search'),
    path('login/',login_fun,name='login'),
    path('signup/',signup_fun,name='signup'),
    path('find_freelancer/',find_freelancer_fun,name='find_freelancer'),
    path('find_work/',find_work_fun,name='find_work'),
    path('post_job/',post_job_fun,name='post_job'),
    path('register_user/',register_user_fun,name='register_user'),
    path('complete_profile/',complete_profile_fun,name='complete_profile'),
    path('logout/',logout_fun,name='logout'),
    path('dashboard/',dashboard_fun,name='dashboard'),
    path('profile_detail/<int:id>/',profile_detail_fun,name='profile_detail'),
    path('chat/<int:id>/',chat_with_user,name='chat'),
    path('inbox/',inbox_fun,name='inbox'),
    path('job_detail/<int:id>/',job_detail_fun,name='job_detail'),
    path('proposals/',proposals_fun,name='proposals'),
    path('accept_bid/<int:id>/',accept_bidfun,name='accept_bid'),
    path('reject_bid/<int:id>/',reject_bid,name='reject_bid'),
    path('contracts/',contract_fun,name='contract'),
    path('contract_detail/<int:id>/',contract_detail_fun,name='contract_detail'),
    path('release_payment/<int:id>/',release_payment,name='release_payment'),
    path('add_review/<int:id>/',add_review,name='add_review'),
    path('earnings/',earning_fun,name='earnings'),
    path('release_payment/<int:id>/',release_payment,name='release_payment'),
    path('admin_dashboard/',admin_dashboard_fun,name='admin_dashboard'),
    path('admin_users/',admin_users_fun,name='admin_users'),
    path('admin_jobs/',admin_jobs_fun,name='admin_jobs'),
    path('admin_payment/',admin_payment,name='admin_payment'),
    path('admin_categories/', admin_categories_fun, name='admin_categories'),
    path('delete_category/<int:id>/', delete_category, name='delete_category'),
    path('delete_user/<int:id>/',delete_user,name='delete_user'),
    path('delete_job/<int:id>/',delete_job,name='delete_job'),
    path('edit_profile/',edit_profile,name='edit_profile'),
    path('myjob/',myjob_client,name='myjob'),
   path('password-change/',password_change_view, name='password_change'),
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
