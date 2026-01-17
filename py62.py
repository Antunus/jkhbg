#Program to find two numbers that are odd occurrence in an array

def printTwoodd(arr,size):

    #XORof2 will hold XOR of two odd occurring elements
    XORof2= arr[0]

    #These will hold 2 odd occurring elements

    x=0
    y=0

    #This will hold rightmost set bit of XORof2
    setbit= 0

    for i in range(1,size):
        XORof2= XORof2 ^ arr[i]

    setbit= XORof2 & ~(XORof2-1)

#If number having set bit at location we need then XOR in x else in y
    for i in range(size):
        if (arr[i] & setbit):
            x= x ^ arr[i]
        else:
            y= y ^ arr[i]

    print("The two elements with odd occurrence are:", x, "and", y)
    
    #Create an empty array
arr = []

#Take array size as input
arr_size = int(input("Enter the size of the array: "))
for i in range(0, arr_size):
    z = int(input("Enter the elements of the array: "))
    arr.append(z)
printTwoodd(arr, arr_size)

