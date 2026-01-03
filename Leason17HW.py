egg=50
milk=20
bread=30
candies=10

total_amount=int(egg+milk+bread+candies)
print(total_amount)

money_given=int(input("enter the money given by customer:"))

if money_given>total_amount:
    due_amount=money_given-total_amount
    print("your due amount is $",due_amount)
elif money_given<total_amount:
    due_amount=total_amount-money_given
    print("please pay $",due_amount,"more")
else:
    print("thanks for shopping with us")