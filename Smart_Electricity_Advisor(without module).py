def find_bill(units):
    if units<=100:
        bill=0
    elif units<=200:
        bill=(units-100)*5
    else:
        bill=(100*5)+(units-200)*8
    return bill

budget=float(input("Enter your monthly budget(Rs):"))
total_units=0
total_watts=0
biggest_units=0
energy_thief=""
thief_watts=0
thief_hours=0
names=[]
units_list=[]

while True:
    name=input("\nAppliance name (or type done)")
    if name.lower()=="done":
        break
    watts=int(input("Power in watts:"))
    hours=float(input("Hours used per day:"))

    daily_units=(watts*hours)/1000
    monthly_units=daily_units*30
    total_units=total_units+monthly_units
    total_watts=total_watts+watts
    names.append(name)
    units_list.append(monthly_units)

    if monthly_units>biggest_units:
        biggest_units=monthly_units
        energy_thief=name
        thief_watts=watts
        thief_hours=hours
bill=find_bill(total_units)

print("\n---Monthly Energy Report---")
print("Total Power Load:",total_watts,"Watts")
print("Total Units Used:",round(total_units,2))
print("Estimated Bill:Rs.",round(bill,2))

if len(names)>0:
    print("\n---Appliance Details---")
    for i in range(len(names)):
        if total_units>0:
            share=(units_list[i]/total_units)*100
        else:
            share=0
        print(names[i],"=",round(units_list[i],2),"units(",round(share,1),"% )")

if energy_thief!="":
    print("\nBiggest Energy Thief:",energy_thief,"(",round(biggest_units,2),"units )")
    if total_units > 100:
        print("Saving Tip:Try to reduce",energy_thief,"usage every day.")
    else:
        print("Good job! You are in the free 0 to 100 units limit.")

if total_watts>4000:
    print("Safety Warning:Load is above 4000W! Do not run all heavy items together.")
else:
    print("Safety Check:Total load is safe(under 4000W).")

if bill>budget:
    extra=bill-budget
    print("Budget Alert: You crossed your budget by Rs.", round(extra,2))
else:
    saved=budget-bill
    print("Budget Check: Great! You saved Rs.",round(saved,2))

if energy_thief!=""and total_units>100:
    print("\n---What-If Hour Reduction---")
    for cut in range(1,4):
        if cut<=thief_hours:
            cut_units=((thief_watts*cut)/1000)*30
            new_units=total_units-cut_units
            if new_units<0:
                new_units=0
            new_bill=find_bill(new_units)
            money_saved=bill-new_bill
            print("If you reduce",cut,"hr/day->New Bill:Rs.",round(new_bill,2),"| Save:Rs.",round(money_saved,2))
