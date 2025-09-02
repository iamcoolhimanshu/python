size=input("what size pizza you want(S/M/L)? ")
bill=0
if size=='S' or size =='S':
    bill=bill+100      #bill+=100
    print("Small Pizza price is 100 Rs.")
elif size=='M' or size=='M':
        bill=bill+200
        print("Medium Pizza price is 200 Rs.")
else:
            bill=bill+300
            print("Large Pizza price is 300 Rs.")

            add_pepperoni=input("Do you want papperoni(Y/N)? ")
            if add_pepperoni=='Y' or add_pepperoni=='Y':
                if size=='S' or size=='S':
                    bill=bill+30
            else:
                    bill=bill+50

                    extra_cheese=input("Do you want extra cheesse(Y/N)?")
                    if extra_cheese=='Y' or extra_cheese=='Y':
                        bill=bill+20
                    print("your final is{bill}")