"""
URL configuration for manager project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from staff import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('logcheck',views.logcheck,name='logcheck'),
    path('', views.showindex, name='showindex'),
    path('insertregistration', views.insertregistration, name='insertregistration'),
    path('forgetpassword', views.forgetpassword, name='forgetpassword'),



    path('insertfarmerdetails',views.insertfarmerdetails,name='insertfarmerdetails'),
    path('insertpayment', views.insertpayment, name='insertpayment'),



    path('insertregistration', views.insertregistration, name='insertregistration'),
    path('showpayment', views.showpayment, name='showpayment'),
    path('showlogin', views.showlogin, name='showlogin'),


    path('showfarmerdetails', views.showfarmerdetails, name='showfarmerdetails'),

    path('showmilktest', views.showmilktest, name='showmilktest'),
    path('deletelogin/<int:pk>', views.deletelogin, name='deletelogin'),



    path('deletemilktest/<int:pk>', views.deletemilktest, name='deletemilktest'),
    path('editmilktest/<int:pk>', views.editmilktest, name='editmilktest'),
    path('update-milk/', views.update_milk, name='update_milk'),
    path('deletepayment/<int:pk>', views.deletepayment, name='deletepayment'),


    path('reports/', views.showreport, name='reports'),

    path('insertmilktest/', views.insertmilktest, name='insertmilktest'),
    path('get-farmer/', views.get_farmer, name='get_farmer'),
    path('insertfarmer', views.insertfarmer, name='insertfarmer'),
    path('farmer_history', views.farmer_history, name='farmer_history'),


    path('payment_page/', views.payment_page),
    path('showwmilk', views.showwmilk, name='showwmilk'),
    path('generate_payment_excel/', views.generate_payment_excel, name='generate_payment_excel'),


    path('operator_dashboard', views.operator_dashboard, name='operator_dashboard'),
    path('farmer_dashboard', views.farmer_dashboard, name='farmer_dashboard'),


    path('rate_settings/', views.rate_settings_view, name='rate_settings'),
    path('update_rate_chart/', views.update_rate_chart, name='update_rate_chart'),
    path('api/get_rates/', views.get_current_rates, name='get_current_rates'),

    path('advance_loan/', views.advance_loan_view, name='advance_loan'),
    path('insert_advance/', views.insert_advance, name='insert_advance'),
    path('manager_dashboard', views.manager_dashboard, name='manager_dashboard'),
    path('get_report_data/', views.get_report_data),
    path('delete_advance/<int:pk>/', views.delete_advance, name='delete_advance'),
    path('delete_farmer/<str:fid>', views.delete_farmer, name='delete_farmer'),
    ]




