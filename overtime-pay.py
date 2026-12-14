try:
    hrs = float(input("Enter Hours: "))
    rate =  float(input("Enter rate: "))
except:
    quit()
if hrs<=40:
    pay = hrs*rate
else:
    pay = 40*rate + 1.5*(hrs-40)*rate
print(pay)