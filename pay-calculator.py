try: 
    hours = float(input("Enter hours: "))
    rate = float(input("Enter rate: "))
except:
    quit()
pay = hours * rate

print("Pay:", pay)