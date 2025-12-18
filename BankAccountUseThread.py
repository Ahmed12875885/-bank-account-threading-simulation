import threading
import time
class  BankAccount:
    def __init__(self,balance = 0):
        self.balance = balance
        self.lock = threading.Lock()
    def diposit (self,amount):
        with self.lock:
            new_balance = self.balance + amount
            time.sleep(0.0001)
            self.balance = new_balance
    def with_draw(self,amount):
        with self.lock:
            if self.balance >= amount:
                new_balance = self.balance - amount
                time.sleep(0.0001)
                self.balance = new_balance
                return True
            return False
def transfer (from_acc,to_acc,amount):
    a ,b = (from_acc,to_acc) if id(from_acc) < id(to_acc) else (to_acc,from_acc)
    
    with a.lock:
        with b.lock:
            if from_acc.balance >= amount:
                from_acc.balance -= amount 
                time.sleep(0.0001)
                to_acc.balance += amount
def bank_simulation():
    acc1 = BankAccount(10000)
    acc2 = BankAccount(5000)
    def worker():
        for _ in range(1000):
            transfer(acc1, acc2, 50)
            transfer(acc2, acc1, 50)        
    threads = [threading.Thread(target=worker) for _ in range(8)]
    for t in threads:
        t.start()

    for t in threads:
        t.join()
    print(f"Account 1: {acc1.balance}, Account 2: {acc2.balance}, Total: {acc1.balance + acc2.balance}")

bank_simulation()


