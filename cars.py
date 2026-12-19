from utils import *
cars = []


# CREATE - add car
def addCar():
    try:
        brand = getText("Brand: ")
        model = getText("Model: ")
        price = getFloat("Price: ")
        year = getInt("Year: ")
        color = getText("Color: ")
        errors = []
        if year < 1886 or year > 2026  :
            errors.append("Year is not corect..")

        if price <= 0:
            errors.append("price is not correct..")
        if errors:
            raise ValueError("\n".join (errors))

        car = {
            "id": max([c["id"] for c in cars], default=0) + 1,
            "brand": brand,
            "model": model,
            "price": price,
            "year": year,
            "color": color
        }

        cars.append(car)

        print("Car added succesfully.")

    except ValueError as e:
        print("some error ocured:", e)

# READ - show car
def showCar(car):
  if len(cars) == 0:
    print("masin yoxdur...")

  else:
    masinId = getInt("axdardiginiz masinin idsini yazin:")
    found = False
    for i in cars:
        if i["id"] == masinId:
            print("-" * 20)
            print("\n")
            print(f"ID: {i["id"]}")
            print(f"Brand: {i["brand"]}")
            print(f"Model: {i["model"]}")
            print(f"Price: {i["price"]}")
            print(f"Year: {i["year"]}")
            print(f"Color: {i["color"]}")
            print("\n")
            print("-" * 20)
            found = True
            break
    if not found:
        print("bele ide sahib masin yoxdur:")
# READ - show all cars
def showAllCars():
    if not cars:
        print("There is not a car.")
        return

    else:
        for car in cars:
          print("-" * 20)
          print("\n")
          print(f"ID: {car["id"]}")
          print(f"Brand: {car["brand"]}")
          print(f"Model: {car["model"]}")
          print(f"Price: {car["price"]}")
          print(f"Year: {car["year"]}")
          print(f"Color: {car["color"]}")
          print("\n")
          print("-" * 20)


# UPDATE - update car
def updateCars():
    if not cars:
        print("There is not a car.")
        return

    carID = getInt("enter Car ID: ")
    car = None

    for i in cars:
        if i["id"] == carID:
            car = i
            break

    if car is None:
        print("Car not found...")
        return

    showCar(car)

    print("""

    1. Price
    2. Color

    """)

    try:
        choice = int(input("enter choice: "))

        if choice == 1:
            car["price"] = getFloat("enter new price: ")
        elif choice == 2:
            car["color"] = getText("enter new color: ")
        else:
            print("wrong choice...")
            return

        print("Car updated.")
        
    except ValueError as e:
        print(e)


# DELETE - delete car
def deleteCar():
    if not cars:
        print("There is not a car.")
        return

    deletedID = getInt("enter Car ID: ")

    for i in cars:
        if i["id"] == deletedID:
            cars.remove(i)
            print("Car deleted.")
            break


def filterByPrice():
    print('''
    1.ascending
    2.descending
    3.Back
   ''' )
    while True:
        choice = getInt("secminizi daxil edin:")
        if choice == 1:
          if len(cars) == 0:
            print("masin yoxdur...")

          else:  
            for i in cars:
                cars.sort(key=lambda i: i["price"])
            print("azdan coxa sortlandi...")

        elif choice == 2:
           if choice == 1:
              if len(cars) == 0:
                 print("masin yoxdur...")
           else:  
            for i in cars:
             cars.sort(key=lambda i: i["price"],reverse=True)
            print("coxdan aza sortlandi...")
        elif choice == 3:
            print("cixis edildi")
            break
        else:
            print("secim yanlisdir...")


def filterByYear():
    print('''
    1.ascending
    2.descending
    3.Back
   ''' )
    choice = getInt("secminizi daxil edin:")
    if choice == 1:
      if len(cars) == 0:
                 print("masin yoxdur...")
      else:  
         for i in cars:
           cars.sort(key=lambda i: i["year"])
         print("azdan coxa sortlandi...")
    elif choice == 2:
      if len(cars) == 0:
                 print("masin yoxdur...")
      else:  
        for i in cars:
         cars.sort(key=lambda i: i["year"],reverse=True)
        print("coxdan aza sortlandi...")
    elif choice == 3:
        print("cixis edildi")
    else:
        print("secim yanlisdir...")
        

def filterCars():
  if len(cars) == 0:
    print("qarajda masin yoxdur")
  elif len(cars) == 1:
    print("qarajda yalniz 1 masin var...")
  else:
     print("""

        1. Filter by Price
        2. Filter by Year
        3. Back

        """)


     while True:

                choice = getInt("enter choice: ")

                if choice == 1:
                    filterByPrice()
                elif choice == 2:
                    filterByYear()
                elif choice == 3:
                    break
                else:
                    print("wrong choice...")