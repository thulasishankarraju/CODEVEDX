from csv_handler import read,write
class UtilityManager:
    def add(self):
        r=read();r.append({"Month":input("Month:"),"Units":input("Units:")});write(r)
    def view(self):
        [print(x) for x in read()]
    def update(self):
        m=input("Month:")
        r=read()
        for x in r:
            if x["Month"]==m:x["Units"]=input("New Units:")
        write(r)
    def delete(self):
        m=input("Month:")
        write([x for x in read() if x["Month"]!=m])
