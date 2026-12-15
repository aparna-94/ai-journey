# count = 0
# tot = 0.0

# while True:
#     userInput = input("Enter a number: ")

#     if userInput == "done":
#         break

#     try:
#         num = float(userInput)
#         count += 1
#         tot += num
#     except:
#         print("Invalid Input")
#         continue

# print("Count:", count)
# print("Total:", tot)
# print("Average:", tot/count)

largest = None
smallest = None
while True:
    userInput = input("Enter a number: ")
    if userInput == "done":
            break
        
    try:
        num = int(userInput)
        if largest is None or num>largest:
            largest = num

        if smallest is None or num<smallest:
            smallest = num

    except:
        print("Invalid input")
        continue

print("Maximum is", largest)
print("Minimum is", smallest)