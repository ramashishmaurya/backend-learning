

def functiondata():
    return 'data is fetched form database okay '


def functonforapi():
    print('i am getting api access')



if __name__ == "__main__" :
    functonforapi()



#  decorator into so  actually when we want to wrap the information inside the decorator okay 


def my_decorator(func) :

    def wrrapper() :

        print('this is  before the function okay ')

        func()


        print('this is after the decorato function')
    return wrrapper



@my_decorator
def func():
    print('hello words how this is working okay')

func()



# from enum import Enum


# class orderstatus(Enum) :

#     PENDING = 'pending'
#     PROCESSING = 'processing'


# order_status = orderstatus.PENDING 

# print(order_status.value)

import json

user = {
    "name": "Rahul",
    "age": 22,
    "city": "Mumbai"
}

json_data = json.dumps(user)

print(json_data)
print(type(json_data))



from enum import Enum

# class variable(Enum) :

#     company_name = 'PEDING' 
# name = variable.company_name

import asyncio

async def  function_getapi(varuibake) :

    getdata = await call_api(url)