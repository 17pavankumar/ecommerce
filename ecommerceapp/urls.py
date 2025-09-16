
from django.urls import path
from ecommerceapp import views

urlpatterns = [
    path('', views.index , name="index"),
    path('contact', views.contact , name="contact"),
    path('about', views.about, name="about"),
    path('sign_in', views.sign_in, name="sign_in"),
    path('base', views.base, name="base"),
    path('checkout',views.checkout,name="checkout")
]