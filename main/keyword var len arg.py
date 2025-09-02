def person(name, **data):
    print(name)
    for i,j in data.items():
        print(i,j)
    person('himanshu', age=18, city='banglore', mobile=6392085869)
