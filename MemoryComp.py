import sys

data_List = [1,2,3,4,5]
data_tuple = (1,2,3,4,5)
data_set = {1,2,3,4,5}
data_string = ("1","2","3","4","5")

print("List memory:",sys.getsizeof(data_List))
print("Tuple memory:",sys.getsizeof(data_tuple))
print("set memory:",sys.getsizeof(data_set))
print("str memory:",sys.getsizeof(data_string))
