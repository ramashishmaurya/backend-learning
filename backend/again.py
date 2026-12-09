

# listarrays = [1 , 4 , 5  , 90 , 4 ]


# def maximumnumber(number) :
#     max_values = max(number)
#     max_number = 0 

#     for i in number :

#         if i < max_values and i > max_number:

#             max_number =  i 
#     return max_number

# print(maximumnumber(listarrays))

# ! that was asked in the interviews okay 

#  find the put all the none zero at the enf 

# numbers = [1 , 0 , 4 , 5 , 0 ]

# def nonzeroatend(number) :

#     result = []

#     for i in number :

#         if i != 0 :
#             result.append(i)

#     for i in number :
#         if i == 0 :
#             result.append(i)
#     return result

# print(nonzeroatend(numbers))
#  check thetest cases how this how  this is only checking the type and vesrion like menstion int sending int or not kay 

# def functioncost(name : str) :

#     return name

# print(functioncost("ashish maurya"))

# from dataclasses import dataclass
#
#   thjsis behaving like the  u have already menstioned all things in the data bhai okay henceright what i can do as make sens eas right okay hence right okay 

# @dataclass
# class abc :
#     name : str 
#     email : str 

# user1 = abc("AShishmaurtya" , "ashshmaury1222gmai.com")
# print(user1.name)
# print(user1.email)


# class abc :
#     def __init__(self , name , email):
#         self.name = name
#         self.email = email


# object = abc("AShish" , "Ramashishmaurya738@gmai.com")

# print(object.name)


# from dataclasses import dataclass

# @dataclass
# class abc :
#     email: str
#     name : int

# boject = abc("AShishmaurya1223@gmail.com" , 12)


# arrrays  = [1  , 2 ,2 , 3 , 4 , 5 , 6]


# def removedulicatednumber(arrays) :

#     result = []

#     for i in arrrays :

#         if i not in result :
#             result.append(i)

#     return result

# print(removedulicatednumber(arrrays))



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


arrays = [1 , 3 , 4  , 5 , 6]

#  u want to search the number okay  o(n)  -- linear time complexity okay right 

#  we have some kinf binaru seach algorith that help this problems to reduce form o(n) -- o(longn)


#  binary search application wokr 


numbers = [3 , 5 , 6 , 8 , 10 , 12 ]
keys = 8

for i in numbers :
    if i ==keys :
        print(i)
