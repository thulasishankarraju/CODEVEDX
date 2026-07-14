from utility import UtilityManager
from predictor import predict_next
m=UtilityManager()
while True:
    print("\n1.Add 2.View 3.Update 4.Delete 5.Predict 6.Exit")
    c=input("Choice: ")
    if c=="1":
        m.add()
    elif c=="2":
        m.view()
    elif c=="3":
        m.update()
    elif c=="4":
        m.delete()
    elif c=="5":
        print("Predicted next month usage:",predict_next())
    elif c=="6":
        break
