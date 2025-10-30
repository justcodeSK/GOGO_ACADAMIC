from django.db import models

class tbl_login(models.Model):
    user = models.CharField(max_length=30)
    pwd = models.CharField(max_length=40)
    category = models.CharField(max_length=30) 
    
 
    class Meta:
         db_table = "tbl_login"

class tbl_bus_route(models.Model):
    bus_route_id = models.CharField(max_length=30)
    route_name = models.CharField(max_length=40)
    start_point = models.CharField(max_length=30) 
    end_point = models.CharField(max_length=30)
    status = models.CharField(max_length=30)
 
    class Meta:
         db_table = "tbl_bus_route"

class tbl_register_bus(models.Model):
    bus_no= models.CharField(max_length=30)
    bus_route_id = models.CharField(max_length=40)
    bus_name = models.CharField(max_length=30) 
    permit_no = models.CharField(max_length=30)
    owner_name = models.CharField(max_length=30)
    address = models.CharField(max_length=30) 
    phone = models.CharField(max_length=30)
    email = models.CharField(max_length=30)
    rc_no = models.CharField(max_length=30) 
    status = models.CharField(max_length=30)
 
    class Meta:
         db_table = "tbl_register_bus"


class tbl_bus_stop(models.Model):
    bus_stop_id = models.CharField(max_length=30)
    stop_name = models.CharField(max_length=40) 
    
 
    class Meta:
         db_table = "tbl_bus_stop"

class tbl_bus_timing(models.Model):
    bus_time_no = models.CharField(max_length=30)
    bus_no = models.CharField(max_length=40)
    bus_route_id = models.CharField(max_length=30) 
    stop_name = models.CharField(max_length=30)
    expected_time = models.CharField(max_length=40)
    remark = models.CharField(max_length=30) 
 
    class Meta:
         db_table = "tbl_bus_timing"


class tbl_ticket_price(models.Model):
    price_no = models.CharField(max_length=30)
    bus_no = models.CharField(max_length=40)
    start_stop = models.CharField(max_length=30) 
    end_stop = models.CharField(max_length=30)
    price = models.CharField(max_length=40)
 
    class Meta:
         db_table = "tbl_ticket_price"


class tbl_ticket(models.Model):
    ticket_no = models.CharField(max_length=30)
    bus_no = models.CharField(max_length=40)
    price_no = models.CharField(max_length=30) 
    date_time = models.CharField(max_length=30)
    amount = models.CharField(max_length=40) 
 
    class Meta:
         db_table = "tbl_ticket"


class tbl_complaint(models.Model):
    comp_id = models.CharField(max_length=30)
    user_id = models.CharField(max_length=40)
    address = models.CharField(max_length=30) 
    complaint = models.CharField(max_length=30)
    date_time = models.CharField(max_length=40)
    status = models.CharField(max_length=30) 
 
    class Meta:
         db_table = "tbl_complaint"


class tbl_busstop_route(models.Model):
    bus_stop_id = models.CharField(max_length=30)
    bus_route_id = models.CharField(max_length=40) 
    
 
    class Meta:
         db_table = "tbl_busstop_route"
# Create your models here.
