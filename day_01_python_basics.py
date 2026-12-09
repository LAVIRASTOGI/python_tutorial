user={"Name":"Lavi","Age":33,"Experience":10,"Monthly salary":10000,"Employed":False}
print(user)


a=20
b=3

print("Addition:", a+b)
print("Subtraction:", a-b)
print("Multiplication:", a*b)
print("Division:", a/b)
print("Floor division:", a//b)
print("Remainder:", a%b)
print("Power:", a**b)



input1 = input("Enter marks:");

if(int(input1) >= 90):
    print("Grade: A")
elif(int(input1)>=75):
    print("Grade: B")
elif(int(input1)>=60):
    print("Grade: C")
elif(int(input1)>=40):
    print("Grade: D")
else:
    print("Fail")


# string is immutable in python. we cannot change the string once it is created. we can create a new string by modifying the existing string.
text =" Hello Python World "

# String methods
# remove leading and trailing spaces
print(text.strip());

print(text.lower());
print(text.upper());

print(text.replace("Python","Javascript"))
print(text);

print(text.strip().split(" "))
# reverse the string
print(text[::-1])
# count number of characters in the string
print(len(text.strip()))
# Check whether Python exists in the string.
print("Python" in text)

# Count the occurrences of o.
print(text.count("o"))


# Palindrome checker

pallindromeText="madamd"

def isPallindrome(text):
    start=0
    end=len(pallindromeText)-1

    while(start<end):
        if(pallindromeText[start]!=pallindromeText[end]):
            return "Not a pallindrome"
        start+=1
        end-=1

    return "Pallindrome"

print(isPallindrome(pallindromeText))



# loopping 1 to 20
even_sum = 0
odd_sum = 0

even_numbers = []
odd_numbers = []

for i in range(1,21):
    if(i%2==0):
        even_sum+=i
        even_numbers.append(i)
    else:
        odd_sum+=i
        odd_numbers.append(i)

#  * is used to unpack the list and print the elements of the list. 
# just like spread operator in javascript.
print("Even numbers:", * even_numbers)
print("Odd numbers:", * odd_numbers)
print("Sum of even numbers:", even_sum)
print("Sum of odd numbers:", odd_sum)



# for

for i in range(1,5):
    if(i==3):
        continue
    print("Executing iteration", i)

print("Task completed")
print("agent stopped")



# 
numbers = [10, 30, 20, 50, 40, 20, 10]

# maximum number in the list
max_number = max(numbers)

# minimum number in the list
min_number = min(numbers)

# sum
sum_numbers = sum(numbers)

# average
average = sum_numbers/len(numbers)

# length of the list
length = len(numbers)

# count of 20
count_20 = numbers.count(20)

# asensding order
asending =numbers.sort()

# descending order
# descending = numbers.sort(reverse=True)

# second largest distinct number in the list
distinct_numbers = list(set(numbers))
distinct_numbers.sort(reverse=True)
second_largest = distinct_numbers[1] if len(distinct_numbers) > 1 else None 

# Unique elements, preserving order
#  set is used to remove duplicates from the list. but it does not preserve the order of the elements. so we need to use a loop to preserve the order of the elements.
unique_numbers = []
for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)  




print("Numbers:", numbers)
print("Maximum number:", max_number)
print("Minimum number:", min_number)
print("Sum of numbers:", sum_numbers)
print("Average of numbers:", average)
print("Length of the list:", length)
print("Count of 20:", count_20)
print("Asending order:", numbers)
# print("Descending order:", numbers)
print("Second largest distinct number:", second_largest)
print("Unique elements:", unique_numbers)



# list built in functions

text=["Hello", "Python", "World"]

text2=text.copy()
text.append("Javascript")
text.insert(1,"Java")
text.remove("World")
text.pop(1)
print()
print("List:", text)
# if not there is any element in the list, it will throw an error. 
# so we need to check whether the element is present in the list or not before removing it.
text.remove("Javad") if "Javad" in text else print("Element not found in the list")
print("Index of 'Python':", text.index("Python"))
print("Count of 'Hello':", text.count("Hello"))

print("Copy of the list:", text2)

text.extend(["C++", "C#"])
print("Extended list:", text)

text.clear()
print("Cleared list:", text)


