import data
import sandwich_maker
import cashier




resources = data.resources
recipes = data.recipes
sandwich_maker_instance = sandwich_maker.SandwichMaker(resources)
cashier_instance = cashier.Cashier()




def main():
    ###  write the rest of the codes ###
    while True:
        decision = input("What size sandwich would you like? (small,medium,large,report,off)").lower()
        if decision == "off":
            break
        elif decision == "report":
            print(f"Bread {resources['bread']} slices")
            print(f"Ham {resources['ham']} slices")
            print(f"Cheese {resources['cheese']} slices")
        elif decision in recipes:
            sandwich = recipes[decision]["ingredients"]
            cost = recipes[decision]["cost"]
            if sandwich_maker_instance.check_resources(sandwich):
                payment = cashier_instance.process_coins()
                if cashier_instance.transaction_result(payment, cost):
                    sandwich_maker_instance.make_sandwich(decision,sandwich)
        else:
            print("Invalid choice")


if __name__=="__main__":
    main()
