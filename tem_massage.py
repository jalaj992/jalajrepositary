tem = int(input("Enter Temrature "))
if(-273.15 > tem):
    print("Temprature is invalid")
if(tem == -273.15):
    print("Temprature is absolute")
if(-273.15 < tem < 0):
    print("Temprature is below freezing")
if(tem == 0):
    print("Temprature is at freezing point")
if(0 < tem < 100):
    print("Temprature is in the normal range")
if(tem == 100):
    print("Temrature is at the boiling point")
if(tem >100):
    print("temrature is above the boiling point")