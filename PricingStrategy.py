from abc import ABC, abstractmethod
import math
import time

from Enum import SpotType, VehicleType
from Ticket import Ticket


class PricingStrategy(ABC):

    @abstractmethod
    def getEstimate(ticket:Ticket):
        pass    


class WeekdayPricingStratergy(PricingStrategy):
    
    def __init__(self):
        self.hourlySpotCosts: dict[SpotType, int] = {
        VehicleType.CAR: 30,
        VehicleType.MOTORCYCLE: 10,
        VehicleType.LARGE: 50,
        }
    

    def getEstimate(self,ticket:Ticket)->int:
        time_in_seconds=int(time.time())-ticket.getEntryTime()
        time_in_hours=time_in_seconds/3600
        print(f"The vehicle spent {time_in_hours}")
        return math.ceil(time_in_hours)*self.hourlySpotCosts[ticket.getVehicleType()]