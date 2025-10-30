from django.shortcuts import render
from apps.models import tbl_register_bus
from apps.models import tbl_bus_route
from apps.models import tbl_bus_stop
from apps.models import tbl_bus_timing

def index(request):
    return render(request,"index.html")
def login(request):
    return render(request,"login.html")
def login1(request):
    return render(request,"login1.html")
def admins(request):
    return render(request,"admins.html")
def review(request):
    return render(request,"review.html")
def complaint(request):
    return render(request,"complaint.html")
def user(request):
    return render(request,"user.html")
def registerbus(request):
    return render(request,"registerbus.html")
def busroute(request):
    return render(request,"busroute.html")
def busstop(request):
    return render(request,"busstop.html")
def bustime(request):
    return render(request,"bustime.html")
def ticketprice(request):
    return render(request,"ticketprice.html")
def ticket(request):
    return render(request,"ticket.html")

def regbus (request):
    if request.method == 'POST':
        data = tbl_register_bus()
        data.bus_no = request.POST.get('busno')
        data.bus_route_id = "na"
        data.bus_name = request.POST.get('busname')
        data.permit_no = request.POST.get('permitno')
        data.owner_name = request.POST.get('ownername')
        data.address = request.POST.get('address')
        data.phone = request.POST.get('mobile')
        data.email = request.POST.get('email')
        data.rc_no = request.POST.get('regno')
        data.status = request.POST.get('status')
        data.save()
        data.bus_route_id = "BUSRID_00" + str(data.id)
        data.save()
        return render(request,"registerbus.html")

def addbusr (request):
    if request.method == 'POST':
        data = tbl_bus_route()
        data.bus_route_id = request.POST.get('busrid')
        data.route_name = request.POST.get('routename')
        data.start_point = request.POST.get('spoint')
        data.end_point = request.POST.get('epoint')
        data.status = request.POST.get('status')
        data.save()
        return render(request,"busroute.html")

def addbusstop (request):
    if request.method == 'POST':
        data = tbl_bus_stop()
        data.bus_stop_id = request.POST.get('busstopid')
        data.stop_name = request.POST.get('stopname')
        data.save()
        return render(request,"busstop.html")

def addbustime (request):
    if request.method == 'POST':
        data = tbl_bus_timing()
        data.bus_time_no = request.POST.get('bustimeno')
        data.bus_no = request.POST.get('busno')
        data.bus_route_id = request.POST.get('busrid')
        data.stop_name = request.POST.get('stopname')
        data.expected_time = request.POST.get('etime')
        data.remark = request.POST.get('remark')
        data.save()
        return render(request,"bustime.html")
