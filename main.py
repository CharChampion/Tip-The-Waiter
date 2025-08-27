# Let's create a function total_calc() that helps us calculate and print out the total amount paid at a restaurant.
# Given a bill amount and the percentage of the bill amount you decide to pay us a tip (tip_perc ),
# this function calculates the total amount you should pay.

def total_calc(bill,tip):
    return bill+(bill*(tip/100))
bill = int(input("Enter the bill."))
tip = int(input("Enter the number of the tip percentage."))
print(total_calc(bill,tip))

