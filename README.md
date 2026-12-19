🚗 CarAppSystem

A console-based car management application written in Python 🐍. It lets you add, view, update, delete and sort cars through a simple text menu. Input is validated so that invalid data (empty fields, wrong numbers, unrealistic years or prices) is rejected. ✅

✨ Features
➕ Add a car with brand, model, price, year and color (the ID is generated automatically)
🔎 View a single car by its ID
📋 View all cars in the garage
✏️ Update a car: change its price or color
🗑️ Delete a car by ID
🔃 Sort cars by price or by year, in ascending or descending order
🛡️ Input validation:
text fields cannot be empty
numeric fields accept only valid numbers (the program asks again on wrong input)
the year must be between 1886 and 2026
the price must be greater than 0
🛠️ Tech Stack
Language: Python 3.12+ 🐍
Concepts: CRUD operations, functions and modules, input validation, exception handling, list sorting with lambda
Dependencies: none (standard library only)
📂 Project Structure
CarAppSystem/
├── main.py     # Entry point: shows the menu and routes the user's choice
├── cars.py     # Car operations: add, show, update, delete, sort
├── utils.py    # Helper functions for validated input (getInt, getFloat, getText)
└── README.md
🧩 How the files work together
File	Responsibility
🖥️ main.py	Runs the main loop, prints the menu and calls the right function
🚘 cars.py	Stores the cars in a list of dictionaries and contains all CRUD and sorting logic
🧰 utils.py	Reusable input helpers that keep asking until the user enters valid data

Each car is stored as a dictionary:

python
{
    "id": 1,
    "brand": "Toyota",
    "model": "Corolla",
    "price": 15000.0,
    "year": 2018,
    "color": "White"
}
🚀 Getting Started
✅ Prerequisites
Python 3.12 or newer (download)
📥 Installation
bash
git clone https://github.com/sanan100/CarAppSystem.git
cd CarAppSystem
▶️ Run
bash
python main.py

No external packages are required. 🎉

🎮 Usage

When the program starts, the main menu appears:

1. addCar
2. showCar
3. showAllCars
4. updateCars
5. deleteCar
6. filterCars
7. break

Enter the number of the action you want and follow the prompts.

Option	What it does
1 ➕	Add a new car
2 🔎	Show one car by its ID
3 📋	Show all cars
4 ✏️	Update the price or color of a car
5 🗑️	Delete a car by ID
6 🔃	Open the sorting menu (by price or by year)
7 🚪	Exit the program

💡 Sorting reorders the list of cars. Use Show All Cars afterwards to see the sorted result.

⚠️ Current Limitations
💾 Data is stored in memory only, so all cars are lost when the program closes
🖥️ Console interface only
🔤 Search by brand or model is not implemented yet
🔮 Planned Improvements
🗄️ Save data permanently with JSON files or SQLite
🔍 Search and filter by brand, model or color
🧱 Refactor cars into a Car class (object-oriented design)
🧪 Add unit tests with pytest
🌐 Add a web or graphical interface
👨‍💻 Author

Sanan Ismayilzadeh 🐙 GitHub: @sanan100 📧 Email: ismayilzadesenan44@gmail.com

⭐ If you like this project, feel free to give it a star!
