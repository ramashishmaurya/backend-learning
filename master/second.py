# import app

# app.functonforapi()


# import time
# import asyncio

# async def functionapi():
#     asyncio.sleep(2)
#     return 'api is valid you can accress that api in within 4 days'


# async def getapiinformation() :


#     durationtolive =  await functionapi()


#     return durationtolive



# async def main() :

#     result  = await getapiinformation()

#     print(result)



# asyncio.run(main())

# import time

# def task1():
#     print("Task 1 started")
#     time.sleep(3)
#     print("Task 1 completed")

# def task2():
#     print("Task 2 started")
#     time.sleep(2)
#     print("Task 2 completed")

# def main():
#     task1()
#     task2()

# main()



import asyncio

async def task1():
    print("Task 1 started")
    await asyncio.sleep(3)
    print("Task 1 completed")

async def task2():
    print("Task 2 started")
    await asyncio.sleep(2)
    print("Task 2 completed")  

async def main():
    await asyncio.gather(
        task1(),
        task2()
    )

asyncio.run(main())



#  function for get_information from the user_data main courses_ as followed right 


def function_getinformation( name : str , age : int) : 
    return 'this is main function get response from users okay hence  right as always better okay '


