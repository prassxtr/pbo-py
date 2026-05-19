class car:
    def __init__(self, name, manufaktur, year, description):
        self.name = "name"
        self.manufaktur="manufaktur"
        self.year= 0 #nilai atribut
        self.description="description"
    
    all_cars=[]
    
    # method
    def info (self):
        print(f"Name: , {self.name} {self.manufaktur}")
        print(f"Year: , self.year")
        print(f"Description: , self.description")

user = car("inova", "toyota", 2020, "sedan milik keluarga")
user.info()