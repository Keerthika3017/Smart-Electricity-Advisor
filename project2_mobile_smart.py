import csv
import os
import socket
import urllib.request
from datetime import datetime
from http.server import HTTPServer,BaseHTTPRequestHandler

budget=500

def find_bill(units):
    if units<=100:
        bill=0
    elif units<=200:
        bill=(units-100)*5
    else:
        bill=(100*5)+(units-200)*8
    return bill

def create_file():
    if not os.path.exists("appliances.csv"):
        f=open("appliances.csv","w",newline="")
        writer=csv.writer(f)
        writer.writerow(["Name","Watts","Hours"])
        writer.writerow(["Ac",1500,5])
        writer.writerow(["Fridge",200,24])
        writer.writerow(["Fan",75,10])
        writer.writerow(["Tv",120,4])
        writer.writerow(["Washing Machine",250,1])
        f.close()

def scan_bill():
    create_file()
    total_units=0
    biggest=0
    thief=""
    items=""

    f=open("appliances.csv","r",newline="")
    reader=csv.reader(f)
    next(reader)
    for row in reader:
        if len(row)<3:
            continue
        name=row[0]
        watts=int(row[1])
        hours=float(row[2])
        units=((watts*hours)/1000)*30
        total_units=total_units+units
        items=items+"<li>"+name+": "+str(round(units,2))+" units</li>"
        if units>biggest:
            biggest=units
            thief=name
    f.close()

    bill=find_bill(total_units)
    return [total_units,bill,thief,biggest,items]

def send_alert(bill,thief):
    if bill>budget:
        extra=round(bill-budget,2)
        url="https://ntfy.sh/keerthi_energy_2026"
        msg="ALERT! Bill is Rs."+str(round(bill,2))+" (Extra Rs."+str(extra)+"). Top user: "+thief
        try:
            urllib.request.urlopen(url,data=msg.encode())
            print("Alert sent to mobile!")
        except:
            print("Internet off - Alert skipped.")

class MyServer(BaseHTTPRequestHandler):
    def do_GET(self):
        data=scan_bill()
        total_units=data[0]
        bill=data[1]
        thief=data[2]
        biggest=data[3]
        items=data[4]

        if bill>budget:
            status="OVER BUDGET!"
        else:
            status="Within Budget"

        page="<html><body>"
        page=page+"<h2>Smart Energy Report</h2>"
        page=page+"<p>Time: "+datetime.now().strftime("%d-%m-%Y %I:%M %p")+"</p>"
        page=page+"<p>Total Units: "+str(round(total_units,2))+"</p>"
        page=page+"<p>Estimated Bill: Rs."+str(round(bill,2))+"</p>"
        page=page+"<p>Status: "+status+"</p>"
        page=page+"<p>Biggest Energy Thief: "+thief+" ("+str(round(biggest,2))+" units)</p>"
        page=page+"<h3>Appliances:</h3><ul>"+items+"</ul>"
        page=page+"</body></html>"

        self.send_response(200)
        self.send_header("Content-type","text/html")
        self.end_headers()
        self.wfile.write(page.encode())

data=scan_bill()
print("Total Units:",round(data[0],2))
print("Bill: Rs.",round(data[1],2))
print("Top User:",data[2])
send_alert(data[1],data[2])

ip=socket.gethostbyname(socket.gethostname())
print("Laptop link: http://localhost:8000")
print("Mobile link: http://"+ip+":8000")

server=HTTPServer(("0.0.0.0",8000),MyServer)
server.serve_forever()


