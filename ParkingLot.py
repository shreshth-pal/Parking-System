from abc import ABC, abstractmethod
import math
import time
from Enum import SpotType, VehicleType
from ParkingSpot import ParkingSpot
from PricingStrategy import PricingStrategy
from SpotManager import SpotManager
from Ticket import Ticket


        



class ParkingLot:
    
    def __init__(self,hourlyRate:int,parkingSpots:list[ParkingSpot],strategy:PricingStrategy):
        self.counter=0
        self.hourlyRate:int=hourlyRate
        self.strategy:PricingStrategy=strategy
        self.spotManager:SpotManager=SpotManager(parkingSpots=parkingSpots)

    
    

    def  getATicket(self,vtype:VehicleType)->Ticket:
        return self.spotManager.addVehicle(vehicle=vtype)
    

    def getDetails(self):
        self.spotManager._getDetails()
        return
    

    def exitVehicle(self,ticket:Ticket)->int:
        cost=self.strategy.getEstimate(ticket)
        self.spotManager.removeVehicle(ticket)
        print(f"Vehicle type {ticket.getVehicleType()} to pay {cost}")
        return cost