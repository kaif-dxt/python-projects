import threading
import time
def walk_cat():
    time.sleep(5)
    print("You finish walking the cat")

def study_economics():
    time.sleep(10)
    print("You finish studying economics")

def get_letter():
    time.sleep(2)
    print("You get a letter")

thread1=threading.Thread(target=walk_cat)
thread1.start()

thread2=threading.Thread(target=study_economics)
thread2.start()

thread3=threading.Thread(target=get_letter)
thread3.start()

thread1.join()
thread2.join()
thread3.join()

print("All work done for the day")