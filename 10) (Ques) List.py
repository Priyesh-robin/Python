

# # Q1) Calculate the average of all the elements in a list :-

# # example:
# # Input : [10 , 20 , 30 , 40]
# # Output : Average = 25.0


# list = [1,2,3,4,5]
# n = len(list)
# sum 

# for elem in list:
#     sum+=elem
# print(f"mean is {sum/n}")




# # Q2) Write a python program to remove duplicate items from the list while keeping 

# # Example : Input : [1,2,3,4,1,4,2,3]
# #           Output : [1,2,3,4]

# # -> Condition don't use set()


# num = [1,3,4,5,3,4,5]
# res = []
# for n in num:
#     if n not in res:
#         res.append(n)
# print(res)




# # Q3) Write a python program to find the largest number in a list

# l = [10,20,30,40,50,32,12,43,21,34,56,78,90,100]

# max = l[0]
# index = 0

# for i in range(1,len(l)):
#     if l[i] > max:
#         index = i
#         max = l[i]


# print(f"Largest number is {max} at index {index}")



# # Q4) Write a python program to find the smallest number in a list

# l = [10,20,30,40,50,32,12,43,21,34,56,78,90,100,3]

# min = l[0]

# for i in range(1,len(l)):
#     if l[i]<min:
#         min = l[i]

# print(f"Smallest number is {min} ")




# # Q5) Sorting a list in ascending order  ( Blubble sort )

# a = [12,23,84,10,20]

# for j in range(len(a)-1):
#     for i in range(len(a)-1):
#         if a[i] > a[i+1]:
#             a[i], a[i+1] = a[i+1], a[i]

# print(a)




# # Q6) Rotate a list to the right by k steps using loop

# a = [1,2,3,4,5]
# k = 2
# i = 0
# while i < k:
#     last = a[-1]
#     for j in range(len(a)-1,0,-1):
#         a[j] = a[j-1]
#     a[0] = last
#     i += 1

# print(a)


# # Method 2 -> Using pop() and insert()

# a = [1,2,3,4,5]
# k = 2

# for i in range(k):
#     Last = a.pop()
#     a.insert(0,Last)
# print(a)




# # Q7) Write a python program to find the second largest number in a list


# # Method 1 -> Using sort()

# a = [2,96,69,77,145,20]
# a.sort()
# print(a[-2])

# # Method 2 -> Without using sort()

# a = [2,96,69,77,145,20]
# largest = a[0]
# second_largest = a[0]

# for i in a:
#     if i > largest:
#         second_largest = largest
#         largest = i
#     elif i > second_largest and i != largest:
#         second_largest = i

# print(second_largest) 


# # # Method 3 -> Using pop() and max()

# a = [2,96,69,77,145,20]
# largest = max(a)
# a.pop(a.index(largest))
# second_largest = max(a)
# print(second_largest)



# # Method 4 -> 

# a = [2,96,69,77,145,20]

# largest = a[0]

# for i in a:
#     if i > largest:
#         largest = i

# a.pop(a.index(largest))
# second_largest = max(a)
# print(second_largest)




# # Q8) write code to merge two lists and sort it in ascending order


# # Method 1 -> Using extend() and sort()

# a = [10,70,30,80]
# b = [50,60,20,40]

# a.extend(b)
# a.sort()
# print(a)


# # Method 2 -> Without using sort() and extend()

# a = [10,70,30,80]
# b = [50,60,20,40]
# c = []
# c.extend(a)
# c.extend(b)

# for j in range(len(c)-1):
#     for i in range(len(c)-1):
#         if c[i] > c[i+1]:
#             c[i], c[i+1] = c[i+1], c[i]

# print(c)





