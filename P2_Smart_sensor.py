import time
import random
import statistics
import csv
import os
from datetime import datetime

def find_bill(units):
    if units <= 100:
        bill = 0
    elif units <= 200:
        bill = (units - 100) * 5
    else:
        bill = (100 * 5) + (units - 200) * 8
    return bill

def show_chart(names, units_list, total_units):
    if total_units == 0:
        return
    print("\n--- Energy Usage Chart ---")
    for i in range(len(names)):
        percent = (units_list[i] / total_units) * 100
        blocks = int(percent / 5)
        bars = "#" * blocks
        print(names[i], ":", bars, round(percent, 1), "%")

def save_history(count, total_units, bill, thief):
    file_name = "energy_history.csv"
    already_there = os.path.exists(file_name)
    with open(file_name, "a", newline="") as f:
        writer = csv.writer(f)
        if not already_there:
            writer.writerow(["Date", "Items", "Total Units", "Bill", "Energy Thief"])
        today = datetime.now().strftime("%d-%m-%Y %I:%M %p")
        writer.writerow([today, count, round(total_units, 2), round(bill, 2), thief])
    print("Report saved to energy_history.csv!")

def read_history():
    file_name = "energy_history.csv"
    if not os.path.exists(file_name):
        print("No saved history found yet!")
        return
    print("\n--- Past Saved Reports ---")
    with open(file_name, "r", newline="") as f:
        reader = csv.reader(f)
        for row in reader:
            print(row)

while True:
    print("\n=== Smart-Plug Energy Analyzer ===")
    print("1. Live ON/OFF Switch (time module)")
    print("2. Auto Sensor Mode (random module)")
    print("3. View Saved History (csv module)")
    print("4. Exit")
    choice = input("Enter choice (1-4): ")

    if choice == "4":
        print("Thank you! Save electricity!")
        break
    elif choice == "3":
        read_history()
    elif choice == "1" or choice == "2":
        names = []
        units_list = []
        biggest_units = 0
        energy_thief = ""

        while True:
            name = input("\nAppliance name (or type done): ")
            if name.lower() == "done":
                break
            watts = int(input("Power in watts: "))
            if choice == "1":
                input("Press Enter to turn ON...")
                start = time.time()
                input("Running! Press Enter to turn OFF...")
                end = time.time()
                hours = round(end - start, 2)
                print("Measured hours (1 sec = 1 hr demo):", hours)
            else:
                hours = round(random.uniform(1, 24), 2)
                print("Auto sensor detected hours/day:", hours)

            daily = (watts * hours) / 1000
            monthly = daily * 30
            names.append(name)
            units_list.append(monthly)

            if monthly > biggest_units:
                biggest_units = monthly
                energy_thief = name

        if len(units_list) > 0:
            total_units = sum(units_list)
            avg_units = statistics.mean(units_list)
            bill = find_bill(total_units)

            print("\n--- Smart-Plug Analysis Report ---")
            print("Date & Time:", datetime.now().strftime("%d-%m-%Y %I:%M %p"))
            print("Total Units Used:", round(total_units, 2))
            print("Average Units per Item:", round(avg_units, 2))
            print("Estimated Bill: Rs.", round(bill, 2))
            if energy_thief != "":
                print("Biggest Energy Thief:", energy_thief, "(", round(biggest_units, 2), "units )")
            show_chart(names, units_list, total_units)
            if biggest_units > 2 * avg_units and energy_thief != "":
                print("High Spike Alert:", energy_thief, "is more than double your average!")
            save_history(len(units_list), total_units, bill, energy_thief)
        else:
            print("No appliances entered!")
    else:
        print("Wrong choice! Please type 1, 2, 3, or 4.")