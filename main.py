


import random
from Enum import SpotType, VehicleType
from ParkingLot import ParkingLot
from ParkingSpot import ParkingSpot
from PricingStrategy import WeekdayPricingStratergy



def main():
    parkingSpots=[]
    for i in range(10):
        parkingSpots.append(ParkingSpot(f"SPOT_{i}",random.choice(list(SpotType))))
    
    parkingLot:ParkingLot=ParkingLot(30,parkingSpots,strategy=WeekdayPricingStratergy())

    tickets=[]
    for i in range(10):
        ticket=parkingLot.getATicket(random.choice(list(VehicleType)))
        if ticket is not None:
            tickets.append(ticket)
        else:
            parkingLot.getDetails()
    parkingLot.getDetails()
    for t in tickets:
        parkingLot.exitVehicle(t)
    parkingLot.getDetails()    

if __name__=="__main__":
    main()