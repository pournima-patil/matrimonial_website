"""
URL configuration for wscubetech project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from service import views 
from django.conf import settings
from django.conf.urls.static import static
from wscubetech.api_views import UsersListAPIView  # import the view
from django.shortcuts import redirect



def redirect_mymatches_html(request):
    return redirect('mymatches')

urlpatterns = [
    path('admin/', admin.site.urls),
   # path('', views.masterPage,name='index'),
    path('index.html', views.masterpage),
    path('about.html', views.about,name='about'),
    path('contactus/', views.contact_view, name='contactus'),
    path('feedback.html', views.feedback_view,name='feedback'),
    path('girlprofile.html', views.girl_profiles_view,name='girlprofile'),
    path('boyprofile.html', views.boy_profile_list,name='boyprofile'),
    path('home.html', views.homepage_view,name='home'),
    path('payment.html', views.payment_page,name='payment'),
    path('paysuccess.html', views.paysuccess,name='paysuccess'),
    #path('plan.html', views.plan, name='plan'),
    path('profile.html', views.profile_all,name='profile'),
    path('register.html', views.register_view,name='register'),
    path('thankyou.html', views.thankyou,name='thankyou'),

    path('userlogin.html', views.login_view,name='userlogin'),
    path('viewedme.html', views.viewedme,name='viewedme'),
    path('viewfullprofile.html',views.view_full_profile_payment,name='viewfullprofile'),
    path('bprofiledetail/<int:id>/', views.bprofiledetail, name='bprofiledetail'),
    path('editprofile.html',views.editprofile,name='editprofile'),

    path('gprofiledetail/<int:id>/', views.gprofiledetail, name='gprofiledetail'),
    path('inbox.html',views.inbox,name='inbox'),
   
     path('mymatches.html', redirect_mymatches_html),
     path('mymatches/', views.mymatches_view, name='mymatches'),

   
    path('successstories.html',views.admin_successstories,name='success_stories'),
    path('reply.html',views.send_reply,name='send_reply'),
    path('uploadphotos.html',views.upload_photos,name='upload_photos'),
    path('plan/basic/', views.basic_payment, name='basic_payment'),
    path('plan/premium/', views.premium_payment, name='premium_payment'),
    #path('', views.homepage, name='home'),
    path('why-perfectjodi/', views.why_perfectjodi_view, name='why_perfectjodi'),
    path('plan/', views.chat_plans_view, name='plan'),
    path('premium-members/', views.premium_members_list, name='premium_members_list'),
    path('success-stories/', views.admin_successstories, name='successstories'),
    path('browse/', views.browse_profiles_redirect, name='browse_profiles_redirect'),
    path('logout/', views.logout_view, name='logout'),
    path('api/users/', UsersListAPIView.as_view(), name='api_users'),
   
    path('send-interest/<int:user_id>/', views.send_interest, name='send_interest'),
    path("my-sent-interests/", views.my_sent_interests, name="my_sent_interests"),
    path("my-received-interests/", views.my_received_interests, name="my_received_interests"),
    path("photo/<int:photo_id>/<str:field>/", views.serve_photo, name="serve_photo"),
    path("update-interest/<int:interest_id>/<str:status>/", views.update_interest_status, name="update_interest_status"),
    path('send-message/<int:receiver_id>/', views.send_message, name='send_message'),
    path("shortlist/<int:user_id>/", views.shortlist_profile, name="shortlist_profile"),
    path("my-shortlist/", views.my_shortlist, name="my_shortlist"),
    path("shortlist/remove/<int:user_id>/", views.remove_shortlist, name="remove_shortlist"),
    path("report-block/<int:user_id>/", views.report_block_user, name="report_block_user"),
     path(
        'view-full-profile-payment/',
        views.view_full_profile_payment,
        name='view_full_profile_payment'
    ),
    path('payment/', views.payment_page, name='payment_page'),
    path('payment/success/', views.payment_success, name='payment_success'),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("admin-dashboard/logout/", views.custom_logout_view, name="custom_logout"),
    path("my-account/", views.my_account, name="my_account"),
    path('contact-us/', views.contact_us, name='contact_us'),
    path('search/', views.search_profiles, name='search_profiles'), 
    path('admin-dashboard/reports/', views.admin_reports, name='admin_reports'),
    path('admin-reports/gender/', views.gender_report, name='gender_report'),
    path('admin-reports/age/', views.age_report, name='age_report'),
    # Age-wise report

    # City-wise report
    path('admin-reports/city/', views.city_report, name='city_report'),
    path('admin-reports/payment/',views.payment_report, name='payment_report'),
    path('admin-reports/feedback/', views.feedback_report, name='feedback_report'),
    path('admin-reports/report-block/', views.report_block_report, name='report_block_report'),
    path('report/datewise/', views.datewise_report, name='datewise_report'),



]
    
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

