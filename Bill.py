def bill(amount,tip):
    total=amount*(1+0.01*tip)
    total=round(total,2)
    print("Total bill is",total)

bill(90,20)


