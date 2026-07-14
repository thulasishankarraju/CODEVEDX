import csv,os
FILE="usage_data.csv"
FIELDS=["Month","Units"]
def ensure():
    if not os.path.exists(FILE):
        with open(FILE,"w",newline="") as f:
            csv.writer(f).writerow(FIELDS)
def read():
    ensure()
    with open(FILE) as f:return list(csv.DictReader(f))
def write(rows):
    with open(FILE,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader();w.writerows(rows)
