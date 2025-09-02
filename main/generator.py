def topTen():
    yield 1
    yield 2
    yield 3
    yield 4
values=topTen()
print(values.__next__())
print(values.__next__())
