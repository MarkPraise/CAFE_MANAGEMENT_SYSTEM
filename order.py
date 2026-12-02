import datetime
import json
import numpy as np

class Order:
    def __init__(self,order_items):
        self.order = order_items
        self.id = self.number_of_orders()

    @property
    def order(self):
        return self._ordr

    @order.setter
    def order(self, order):
        self._ordr = order

    @staticmethod
    def number_of_orders():
        try:
            with open("orders.json") as file:
                return len(json.load(file))
        except json.decoder.JSONDecodeError:
            return 0
        except FileNotFoundError:
            return 0

    @staticmethod
    def total_amount_spent(order):
        return np.sum(order["total"])

    def save_orders(self, user):
        with open("orders.json","r+") as file:
            order = {"id":self.id,"customer_name":user,"order":self.order,"date":str(datetime.date.today())}

            try:
                orders = json.load(file)

            except json.decoder.JSONDecodeError:
                json.dump([order],file, indent=2)
            
            else: 
                file.truncate()
                file.seek(0)
                orders.append(order)
                json.dump(orders, file, indent = 2)

def main():
    print(datetime.date.today())

if __name__ =="__main__":
    main()
        