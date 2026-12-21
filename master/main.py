from fastapi import FastAPI


app = FastAPI()

@app.get('/getdata/')
def functiongetedata() :
    return 'return datainformation to api okay'

import asyncio

loops = asyncio.get_running_loop()
future = loops.create_future()

loops.call_later(2 , future.set_result ,  ' this apoi wil be get data product food to delivert the address soon okay ')

from multiprocessing import Process

def task(name) :
    print(name , 'task is running')


if __name__ == "__main___" :

    p1 = Process( target=task , args=('arguments A'))
    p2  = Process(target=task , args=('argument B '))

    p1.start()
    p2.start()

    p1.join()
    p2.join()



#  this is impliment just to make sure that ki if ur sending the https request means synchr that will be  thread blocked okay for speciefic time then u  it comr to other thread okay 


# asyncClient used for creating the  asynchronous http client for that  we used this method okay 


