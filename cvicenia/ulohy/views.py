from django.shortcuts import render, HttpResponse 
from datetime import date

def ahoj(request):
    return HttpResponse("Ahoj Svet!")

def o_mne(request):
    kontext = {
        "meno": "Jakub",
        "vek": 17,
        "zaluby":["skola", "matematika", "hokej"],
    }
    return render(request, "ulohy/o_mne.html", kontext)

def rozvrh(request):
    hodiny = [
        {"cislo": 1,"predmet": "Programovanie"},
        {"cislo": 2,"predmet": "Programovanie"},
        {"cislo": 3,"predmet": "Matematika"},
        {"cislo": 4,"predmet": "Prax"},
        {"cislo": 5,"predmet": "Prax"},
        {"cislo": 6,"predmet": "Anglický jazyk"},
    ]
    return render(request, "ulohy/rozvrh.html", {"den": "Pondelok", "hodiny":hodiny})

def pozdrav(request):
    meno = request.GET.get("meno", "")
    return render(request, "ulohy/pozdrav.html", {"meno":meno})

def sucet(request):
    vysledok= None
    if request.method == "POST":
        a = int(request.POST["a"])
        b = int(request.POST["b"])
        vysledok= a + b
    return render(request, "ulohy/sucet.html", {"vysledok": vysledok})


def obdlznik(request):
    obvod = None
    obsah = None

    if request.method == "POST":
        sirka = float(request.POST["sirka"])
        vyska = float(request.POST["vyska"])

        obvod = round(2 * (sirka + vyska), 2)
        obsah = round(sirka * vyska, 2)

    return render(request, "ulohy/obdlznik.html", {"obvod": obvod, "obsah": obsah})


def vek(request):
    vek = None

    if request.method == "POST":
        rok = int(request.POST["rok"])
        dnes = date.today()

        vek = dnes.year - rok

    return render(request, "ulohy/vek.html", {"vek": vek})


def index(request):
    return render(request, "ulohy/index.html")

def du2_vizitka(request):
    data = {
        "meno": "Jakub Vrškový",
        "trieda": "3.AT",
        "vek": 17,
        "predmety": [
            "Programovanie",
            "Matematika",
            "Informatika",
        ],
    }

    return render(request, "domace/du2_vizitka.html", data)

def du3_teplota(request):
    vysledok = None

    if request.method == "POST":
        teplota = float(request.POST.get("teplota"))
        smer = request.POST.get("smer")

        if smer == "C_F":
            vysledok = round(teplota * 9 / 5 + 32, 1)
            vysledok = str(vysledok) + " °F"

        elif smer == "F_C":
            vysledok = round((teplota - 32) * 5 / 9, 1)
            vysledok = str(vysledok) + " °C"

    return render(request, "domace/du3_teplota.html", {
        "vysledok": vysledok
    })



def bmi(request):
    vysledok = None
    kategoria = ""

    if request.method == "POST":
        try:
            hmotnost = float(request.POST.get("hmotnost"))
            vyska = float(request.POST.get("vyska"))

            if hmotnost <= 0 or vyska <= 0:
                vysledok = "Zadaj kladné hodnoty."
            else:
                vyska = vyska / 100
                bmi_hodnota = hmotnost / (vyska ** 2)

                if bmi_hodnota < 18.5:
                    kategoria = "Podváha"
                elif bmi_hodnota < 25:
                    kategoria = "Normálna hmotnosť"
                elif bmi_hodnota < 30:
                    kategoria = "Nadváha"
                else:
                    kategoria = "Obezita"

                vysledok = round(bmi_hodnota, 2)

        except (ValueError, TypeError):
            vysledok = "Zadaj správne údaje."

    return render(request, "ulohy/bmi.html", {
        "vysledok": vysledok,
        "kategoria": kategoria
    })


def prevod_casu(request):
    vysledok = None

    jednotky = {
        "sekundy": 1,
        "minuty": 60,
        "hodiny": 3600,
        "dni": 86400
    }

    if request.method == "POST":
        try:
            hodnota = float(request.POST.get("hodnota"))
            z = request.POST.get("z")
            na = request.POST.get("na")

            if hodnota < 0:
                vysledok = "Zadaj kladnú hodnotu."
            elif z not in jednotky or na not in jednotky:
                vysledok = "Vyber správne jednotky."
            else:
                vysledok = hodnota * jednotky[z] / jednotky[na]
                vysledok = round(vysledok, 4)

        except (ValueError, TypeError):
            vysledok = "Zadaj správnu hodnotu."

    return render(request, "ulohy/prevod_casu.html", {
        "vysledok": vysledok
    })


def kalkulacka(request):
    vysledok = None

    if request.method == "POST":
        try:
            cislo1 = float(request.POST.get("cislo1"))
            cislo2 = float(request.POST.get("cislo2"))
            operacia = request.POST.get("operacia")

            if operacia == "+":
                vysledok = cislo1 + cislo2
            elif operacia == "-":
                vysledok = cislo1 - cislo2
            elif operacia == "*":
                vysledok = cislo1 * cislo2
            elif operacia == "/":
                if cislo2 == 0:
                    vysledok = "Nulou sa nedá deliť."
                else:
                    vysledok = cislo1 / cislo2
            elif operacia == "%":
                vysledok = cislo1 * cislo2 / 100
            elif operacia == "**":
                vysledok = cislo1 ** cislo2
            else:
                vysledok = "Neznáma operácia."

            if isinstance(vysledok, float):
                vysledok = round(vysledok, 4)

        except (ValueError, TypeError, OverflowError):
            vysledok = "Zadaj správne čísla."

    return render(request, "ulohy/kalkulacka.html", {
        "vysledok": vysledok
    })
