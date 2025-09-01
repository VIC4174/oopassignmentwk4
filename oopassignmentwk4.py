class smartphone :
    def __init__(self,storage,battery):
        self.storage=storage
        self.battery=battery
redmi = smartphone("128gb","4000mah")
samsung = smartphone("256gb","5000mah")
print("redmi has an internal storage of",redmi.storage)
print("redmi has a battery capacity of", redmi.battery)    
print("samsung has an internal storage of",samsung.storage)  
print("samsung has a battery capacity of" , samsung.battery)          

