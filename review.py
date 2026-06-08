# Review 1
def add_to_list(value, my_list):
    # my_list=[]， make the list have only one element

    my_list.append(value)
    return my_list
 
# Review 2
def format_greeting(name, age):

    # name and age must be string
    if not isinstance(name, str) or not isinstance(age, str):
        raise ValueError("Both name and age must be strings.")
    return "Hello, my name is "+name+" and I am "+age+" years old."


# Review 3
class Counter:
    count = 0
    def __init__(self):
        self.count = 0
    # add increment function to increase count by 1    
    def increment(self):
        self.count += 1    
    def get_count(self):
        return self.count
 
# Review 4
import threading
class SafeCounter:
    def __init__(self):
        self.count = 0
        # add lock 
        self.lock = threading.Lock()
    def increment(self):
        # make sure only the thread get lock can increase 
        with self.lock:                    
            self.count += 1
        
 
def worker(counter):
    for _ in range(1000):
        counter.increment()
 
counter = SafeCounter()
threads = []
for _ in range(10):
    t = threading.Thread(target=worker, args=(counter,))
    t.start()
    threads.append(t)
 
for t in threads:
    t.join()
 
# Review 5
def count_occurrences(lst):
    counts = {}
    for item in lst:
        if item in counts:
            counts[item] = counts[item]+ 1
        else:
            counts[item] = 1
    return counts