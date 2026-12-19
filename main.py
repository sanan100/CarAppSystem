from cars import *

def app():
    print('''
        1.addCar
        2.showCar
        3.showAllCars
        4.updateCars
        5.deleteCar
        6.filterCars
        7.break
         ''')
    while True:
         
        choice = int(input("seciminizi daxil edin:"))

        if choice == 1:
            addCar()
        elif choice == 2:
           showCar(cars)
        elif choice == 3:
            showAllCars()
        elif choice == 4:
            updateCars()
        elif choice == 5:
            deleteCar()
        elif choice == 6:
            filterCars()
        elif choice == 7:
            print("PROGRAM BAGLANIR")
            break
        else:
            print("bele bir secim yoxdur...")
app()
