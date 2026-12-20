

listarrays = [1 , 4 , 5  , 90 , 4 ]


def maximumnumber(number) :
    max_values = max(number)
    max_number = 0 

    for i in number :

        if i < max_values and i > max_number:

            max_number =  i 
    return max_number

print(maximumnumber(listarrays))

# ! that was asked in the interviews okay 

#  find the put all the none zero at the enf 

numbers = [1 , 0 , 4 , 5 , 0 ]

def nonzeroatend(number) :

    result = []

    for i in number :

        if i != 0 :
            result.append(i)

    for i in number :
        if i == 0 :
            result.append(i)
    return result

print(nonzeroatend(numbers))
 check thetest cases how this how  this is only checking the type and vesrion like menstion int sending int or not kay 

def functioncost(name : str) :

    return name

print(functioncost("ashish maurya"))

from dataclasses import dataclass

#   thjsis behaving like the  u have already menstioned all things in the data bhai okay henceright what i can do as make sens eas right okay hence right okay 

@dataclass
class abc :
    name : str 
    email : str 

user1 = abc("AShishmaurtya" , "ashshmaury1222gmai.com")
print(user1.name)
print(user1.email)


class abc :
    def __init__(self , name , email):
        self.name = name
        self.email = email


object = abc("AShish" , "Ramashishmaurya738@gmai.com")

print(object.name)


from dataclasses import dataclass

@dataclass
class abc :
    email: str
    name : int

boject = abc("AShishmaurya1223@gmail.com" , 12)


arrrays  = [1  , 2 ,2 , 3 , 4 , 5 , 6]


def removedulicatednumber(arrays) :

    result = []

    for i in arrrays :

        if i not in result :
            result.append(i)

    return result

print(removedulicatednumber(arrrays))



#  we will starte somethings else proved okat henc righ oaky 


#  as make sense as right hecn what i can make snese as as righ hencwe what i can do as maek sense as how i can do as ri

# replabe the swap the nuiber using the pointer okay


listarrays = [ 1  , 2 , 3 , 4 , 5]
print("Before the reverse number")
print(listarrays)

def reversenumber(number) :
    left = 0 

    right = len(number) - 1 

    while(left < right) :

        number[left] , number[right] = number[right] , number[left]

        left+= 1 
        right-=1 

    return number

#  if i have a even number okay righ thence okay then i would i need like a all the buner will be repllabe righ tif yhe odd the noned to replau e middle oe 



#  thins is how this is working in such ways this will make snse as revse number as good


print("after reverse the number")

print(reversenumber(listarrays))


#  work om the binary search this search is used bhai 


#  bunary search how i can utilized this things okay 


# arrays = [1 , 3 , 4  , 5 , 6]

#  u want to search the number okay  o(n)  -- linear time complexity okay right 

#  we have some kinf binaru seach algorith that help this problems to reduce form o(n) -- o(longn)


#  binary search application wokr 


numbers = [3 , 5 , 6 , 8 , 10 , 12 ]
keys = 8

for i in numbers :
    if i ==keys :
        print(i)


#  here for the binary search application needs to solve okay 
arrays = [2 , 4 , 12, 8 , 10]
keys = 6 

def binarysearchalgorithm(arrays , key) :

    start = 0 
    end = len(arrays) - 1 

    if key not in arrays :
        return 'keys not available in list'

    while start <=end :
        midpoint =  (start + end) // 2 

        if arrays[midpoint] == keys : 
            return midpoint

        if arrays[midpoint] < keys :
            start = midpoint + 1 

        else:
            end = midpoint - 1 


#  here is the printing the algoriths as workd this is how this is right as make sense as right okay 

print(binarysearchalgorithm(arrays , keys))


#  this is show this algoriuth is working and time complexity for 


# like when you seach somethings okay 


arrays = [ 1 , 3 , 4 , 5 ] 

keys =  5

def  indexfinder(arrays , keys) : 
    j = -1

    for i in arrays :

        j+= 1  
        #  kts better defiend the -q and add ples this first time it will be -1+ 1 = 0 


        if (i == keys) :

            return j 



print("the index number that values present is  : ")
print(indexfinder(arrays , keys))


#  lets do the selection sort here okay 


# arrays = [30 , 25 , 20 , 10 , 15]

#  task is to  arrange the number arays in ascending order 

def selectionsortalgorithm(arrays) :

    for i  in range( 1 , len(arrays)) :  

        current = arrays[i]

        j =  i - 1 

        while( j >=0 and current < arrays[j]) :

            arrays[j+1] = arrays[j]

            j = j - 1  

        arrays[j+1] = current


    return arrays


print(selectionsortalgorithm(arrays))  


# ! merge sort available worked here right 

# midpoint = start + (end - start) / 2    

arr = [8, 4, 6, 2, 9, 1]

def mergesortalogorithm(arrays) :

    #  this is base case the the recursive will be brake okay 

    if len(arrays) <= 1 :

        return arrays

    midpoint = len(arrays) // 2 

    left = arrays[:midpoint]
    right = arrays[midpoint :]

    #  to merge both sorted part 

    left = mergesortalogorithm(left)
    right = mergesortalogorithm(right)

    return merge(left , right)

def merge(left , right) :

    result = []

    i = 0 
    j =  0 

    while i < len(left) and j < len(right) :

        if left[i] < right[j] :

            result.append(left[i])

            i += 1 

        else:
            result.append(right[j])
            j+= 1 

    result.extend(left[i:])
    result.extend(right[j:])

    return result

print(mergesortalogorithm(arr))


arr = [4 , 5 , 6 , 7 , 0 , 1 , 2 ]
target = 0 

def rotatearrays(arr , target ) :

    start = 0 
    end = len(arr) - 1 

    while(start <= end) :




#  this is will be __init__ test code will be written here okay 

