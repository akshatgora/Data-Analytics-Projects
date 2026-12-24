def get_numbers():
    for i in range(5):
        yield i

for x in get_numbers():
    print(x)

a = get_numbers()
print(next(a))
print(next(a))
print(next(a))