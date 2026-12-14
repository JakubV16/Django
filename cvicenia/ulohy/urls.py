from django.urls import path 
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path('ahoj/', views.ahoj, name='ahoj' ),
    path("o_mne", views.o_mne, name='o_mne'),
    path("rozvrh/", views.rozvrh, name='rozvrh'),
    path("pozdrav/", views.pozdrav, name='pozdrav'),
    path("sucet/", views.sucet, name='sucet'),
    path("kalkulacka/", views.kalkulacka, name="kalkulacka"),
    path("obdlznik/", views.obdlznik, name="obdlznik"),
    path("vek/", views.vek, name="vek"),
    path("du2_vizitka/", views.du2_vizitka, name="du2_vizitka"),
    path("teplota/", views.du3_teplota, name="du3_teplota"),
    path("bmi/", views.bmi, name="bmi"),
    path("prevod_casu/", views.prevod_casu, name="prevod_casu"),
    path("kalkulacka/", views.kalkulacka, name="kalkulacka"),

]