from Enum import SpotType


class ParkingSpot:
    def __init__(self,id,type):
        self.id:str=id
        self.type:SpotType=type

    def getType(self)->SpotType:
        return self.type
    def getId(self)->str:
        return self.id
    
    def __repr__(self):
       return f"{self.getId()} {self.getType()}"