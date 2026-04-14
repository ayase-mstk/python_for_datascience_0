ft_list = ["Hello", "tata!"]  # mutable sequence type
ft_tuple = ("Hello", "toto!") # imutable sequence type
ft_set = {"Hello", "tutu!"}   # set type
ft_dict = {"Hello" : "titi!"} # mapping type

ft_list[1] = "World!"
ft_tuple = ("Hello", "Japan!")
ft_set.symmetric_difference_update({"tutu!", "Tokyo!"})  # set ^= other
ft_dict["Hello"] = "42Tokyo!"


print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)

