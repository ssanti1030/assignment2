class Cashier:
    def __init__(self):
        pass

    def process_coins(self):
        print("Insert money")
        coins ={
            "quarters": 0.25,
            "dimes": 0.10,
            "nickels": 0.05,
            "pennies": 0.01
        }
        total = 0
        for coin_name, coin_value in coins.items():
            total += int(input(f"how many {coin_name}?")) * coin_value
        return total
    def transaction_result(self, coins, cost):
        """Return True when the payment is accepted, or False if money is insufficient.
           Hint: use the output of process_coins() function for cost input"""
        ##
        if coins >= cost:
            change = coins - cost
            if change > 0:
                print(f"Here is the {change:.2f}")
            return True
        else:
            print(f"Not emough money.")
            return False