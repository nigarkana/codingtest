# #print Mahid
# name = "Mahid"
# print(name)
#
# #print from end
# print(name[::-1])
# print(reversed(name))
#
# #print one letter
# for letter in reversed(name):
#     print(letter)
#
# #store reversed string in an array
# reversed_array = list(name[::-1])
# print(reversed_array)

name = "Mahid"
print(name)

#print name one letter and down
name = "Mahid"
for letter in name:
    print(letter)

#print string reverse
name1 = "Mahad"
print(name1[::-1])

#print reverse in one by one
for ch in reversed(name1):
    print(ch)
#print name in the array
name2 = list("Uddin")
print(name2)

#Add Mahid after Uddin
name2.append("Mahid")
print(name2)

name3 = list("Mahad")
name3.insert(1, "Mahid")
print(name3)

