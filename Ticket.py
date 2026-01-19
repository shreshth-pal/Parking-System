import math
import random
import time
from Enum import SpotType, VehicleType
from ParkingSpot import ParkingSpot



class Ticket:
    
    def __init__(self,id,vehicleType,spotId):
        self.id:str=id
        self.entryTime: int = int(time.time()) - random.choice([3600, 1800, 5400, 7200, 4500])
        self.vehicleType:VehicleType=vehicleType
        self.spotId:str=spotId
        

    def getID(self)->str:
        return self.id
    
    def getEntryTime(self)->int:
        return self.entryTime
    
    def getVehicleType(self)->VehicleType:
        return self.vehicleType
    
    def getSpotId(self)->str:
        return self.spotId
