from ft_filter import ft_filter

print("=== filter() ===")
print(filter.__doc__)
print(filter(lambda x: x > 2, [1, 2, 3, 4, 5]))
print(filter(None, [0, 1, False, 2, "", "hello"]))

a = list(filter(lambda x: x > 2, [1, 2, 3, 4, 5]))
b = list(filter(None, [0, 1, False, 2, "", "hello"]))

c = tuple(filter(lambda x: x > 2, (1, 2, 3, 4, 5)))
d = tuple(filter(None, (0, 1, False, 2, "", "hello")))

print(a)
print(b)
print(c)
print(d)

print(type(a))
print(type(b))
print(type(c))
print(type(d))


print("=== ft_filter() ===")
print(ft_filter.__doc__)
print(ft_filter(lambda x: x > 2, [1, 2, 3, 4, 5]))
print(ft_filter(None, [0, 1, False, 2, "", "hello"]))

a = list(ft_filter(lambda x: x > 2, [1, 2, 3, 4, 5]))
b = list(ft_filter(None, [0, 1, False, 2, "", "hello"]))
c = tuple(ft_filter(lambda x: x > 2, (1, 2, 3, 4, 5)))
d = tuple(ft_filter(None, (0, 1, False, 2, "", "hello")))
print(a)
print(b)
print(c)
print(d)
print(type(a))
print(type(b))
print(type(c))
print(type(d))
