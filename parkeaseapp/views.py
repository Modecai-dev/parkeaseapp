from django.shortcuts import render


# Create your views here.
# creating our login view
def login(request):
    return render(request, "login.html")


# creating our register vehicle view
def reg_vehicle(request):
    return render(request, "reg_vehicle.html")


# creating our register person view
def reg_person(request):
    return render(request, "reg_person.html")


# creating our register out vehicle view
def regout_vehicle(request):
    return render(request, "regout_vehicle.html")


vehicle = {
"plate": "UAA 123B",
"type": "Truck",
"hours": 4,
"fee": 5000,
"driver_name": "Okello James",
}
