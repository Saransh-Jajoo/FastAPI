"""
OOPS Learning 

"""

class Land:
    all_lands = []
    def __init__(self, land_id, location, area, price, latitude, longitude):
        self.land_id = land_id
        self.location = location
        self.area = area
        self.price =price
        self.latitude = latitude
        self.longitude = longitude
        self.is_available = True
        Land.all_lands.append(self)
        
    def price_per_sqft(self):
        return f"Price per Sq. Ft of Land {self.land_id} is Rs.{round(self.price / self.area, 2)}"   
    
    def mark_as_sold(self):
        self.is_available = False
    
    def show_available(self):
        available = []
        for land in Land.all_lands:
         if land.is_available:
             available.append(land)
        return available
    
    def who_am_i(self):
        print(self)           # uses your __str__
        print(self is plot1)  # is self literally the same object as plot1?
    
    def get_status(self):
        return "Available" if self.is_available else "Sold"

    def __str__(self):
        return f"[{self.land_id}] {self.location} | {self.area} | Rs.{self.price} | {self.get_status()}"

    def __repr__(self):
        return (f"Land(land_id={self.land_id}, location='{self.location}', "
            f"area={self.area}, price={self.price}, "
            f"latitude={self.latitude}, longitude={self.longitude}, "
            f"status='{self.get_status()}')")


plot1 = Land(101, "Kolhapur", 1024, 17000000, 56.33, 110.36)
plot2 = Land(102, "Mumbai", 750, 52000000, 65.35, 111.32)
plot3 = Land(103, "Pune", 950, 27000000,  85.35, 68.96)

print(plot1.price_per_sqft())
plot2.mark_as_sold()
print(plot2.price_per_sqft())
lands = [plot1, plot2, plot3]

for land in lands:
    print(land)

print("\n")

for land in plot1.show_available():
    print(land)

print("\n")

print(plot1)      # uses __str__
print([plot1])    # list -> uses __repr__

print("\n")

plot1.who_am_i()
plot2.who_am_i()
print("\n")

print([plot1])