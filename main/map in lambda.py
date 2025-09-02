nums=[3,2,6,8,10,12,11]
evens=list(filter (lambda n : n%2==0,nums))
doubles=list(map(lambda n : n*2,evens))
print(doubles)