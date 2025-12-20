'''s = set()
n = input("enter number: ")
s.add(int(n))
n = input("enter number: ")
s.add(int(n))
n = input("enter number: ")
s.add(int(n))
n = input("enter number: ")
s.add(int(n))
n = input("enter number: ")
s.add(int(n))
n = input("enter number: ")
s.add(int(n))
n = input("enter number: ")
s.add(int(n))

print(s)'''

s = set()#first lets create an empty set where i would be putting all the numbers
count = 7#and i want that 7 numbers, and it would be uniques because set doesn't have repetition

while len(s) < count:#as long as there are not 7 numbers in the length of s, keep counting
    try:#now lets try
        n = int(input("enter a number: "))#give enter a number and the value in it would be converted to integer and that would be put in n
        s.add(n)#and add that integer named n to s
    except ValueError:#if something else happens give this valueerror
        print("please enter a valid integer")
print(s)