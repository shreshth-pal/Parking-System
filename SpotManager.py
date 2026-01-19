from Enum import SpotType, VehicleType
from ParkingSpot import ParkingSpot
from Ticket import Ticket


class SpotManager():
    def __init__(self,parkingSpots:list[ParkingSpot]):
        self.ParkingSpots:list[ParkingSpot]=parkingSpots
        self.AllotedSpots:set[str]=set()
        self.Activetickets:map[str,Ticket]={}
        self._counter:int=0
    
    def _getDetails(self):
        for ps in self.ParkingSpots:
            if ps.getId() in self.AllotedSpots:
                print(f"Parking spot occupied {ps}")
            else:
                print(f"Parking spot unoccupied {ps}")

    def getParkingSpotType(self,vehiclType:VehicleType)->SpotType:
        if vehiclType==VehicleType.CAR:
            return SpotType.CAR
        elif vehiclType==VehicleType.MOTORCYCLE:
            return SpotType.MOTORCYCLE
        else:
            return SpotType.LARGE


    def _getAParkingSpot(self,vtype:VehicleType)->ParkingSpot:
        spotType=self.getParkingSpotType(vtype)
        for spot in self.ParkingSpots:
            if spot.getId() not in self.AllotedSpots and spot.getType()==spotType:
                return spot
        return None

    def addVehicle(self,vehicle:VehicleType)->Ticket:
        spot=self._getAParkingSpot(vehicle)
        if spot is None:
            print(f"could not find space for {vehicle}")
            return None
        ticket:Ticket=Ticket(
            id=f"ticket_{self._counter}",
            vehicleType=vehicle,
            spotId=spot.getId()
            )
        self._counter+=1
        self.AllotedSpots.add(spot.getId())
        self.Activetickets[ticket.getID()]=ticket        
        return ticket
    
    def removeVehicle(self,ticket:Ticket):
        self.AllotedSpots.remove(ticket.getSpotId())
        del self.Activetickets[ticket.getID()]