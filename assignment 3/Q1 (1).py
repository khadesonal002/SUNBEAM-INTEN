def show_details(name,age,city):
    city_upper = city.upper()

    print(f"Name:{name}")
    print(f"Age:{age}")
    print(f"City:{city_upper}")

    if age < 18:
        print ("Catagory: Minor")

    elif 18 <= age <=59:
        print("Catagory:Adult")

    else:
        print("Catagory:Senior Citizen")

show_details("Avadhut",24,"Pune")
