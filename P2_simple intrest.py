actual_money=int(input())
time=int(input())
Rate_of_interest=int(input())
interest=((actual_money*time*Rate_of_interest)/100)
print("interest:",interest)
total=actual_money+interest
print(total)