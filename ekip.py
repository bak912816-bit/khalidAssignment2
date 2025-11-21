#Dataclass
from dataclasses import dataclass
@dataclass
class SmartMeter:
    serial_id: str 
    district: str 
    kwh_usage: float 
    is_solar: bool
pilot_unit= SmartMeter("RBT-01","technopolis",120.5,True)
print(pilot_unit)
print("meter",pilot_unit.serial_id,"is located in",pilot_unit.district,".")
#Fonction
def deploy_meter(distric_name:str):
    return SmartMeter("NEW-UNIT",distric_name,0.0,False)

#def upgrade
class Oldcounter:
    def __init__(self, id, val):
        self.id= val
        self.val=val
def  upgrade_infrastructure(old_counter:Oldcounter):
    return SmartMeter(old_counter.id,"UNKNOWN",old_counter.val,False)
#the network
rabat_grid =[SmartMeter("RBT-01", "agdal", 100.0, False),
SmartMeter("RBT-02", "hay_riad", 250.4, True),
SmartMeter("RBT-03", "technopolis", 80.2, False)]
#Safety check
def check_status(grid_list:list):
    if not grid_list:
        return "Offline"
    else:
        return "Online"
NewMeter=SmartMeter("RBT-X", "yakoub_el_mansour",150.0,True )
rabat_grid.append(NewMeter)
repair_bench=rabat_grid.pop(0)
print(repair_bench in rabat_grid)
print(rabat_grid[-1].kwh_usage)
from bakery import assert_equal
assert_equal(deploy_meter("Agdal"),SmartMeter("NEW-UNIT","Agdal",0.0,False))
assert_equal(check_status([]),"Offline")
assert_equal(check_status(rabat_grid), "Online")




    

