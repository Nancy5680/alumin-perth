print("Alumni Manager is working!")
import csv

# alumni.csv file kholna
with open("alumni.csv", newline="", encoding="utf-8") as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row)
        import csv

FILENAME = "alumni.csv"

def show_all():
    with open(FILENAME, newline="", encoding="utf-8") as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            print(row)

def search_by_name(name):
    with open(FILENAME, newline="", encoding="utf-8") as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            if name.lower() in row[0].lower():  # मान लो पहला column name है
                print(row)

def add_alumni(record):
    with open(FILENAME, "a", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(record)
    print("New alumni added!")

# Menu system
while True:
    print("\n--- Alumni Manager ---")
    print("1. Show All Alumni")
    print("2. Search by Name")
    print("3. Add Alumni")
    print("4. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == "1":
        show_all()
    elif choice == "2":
        name = input("Enter name to search: ")
        search_by_name(name)
    elif choice == "3":
        name = input("Enter name: ")
        year = input("Enter year: ")
        course = input("Enter course: ")
        add_alumni([name, year, course])
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Invalid choice! Try again.")
