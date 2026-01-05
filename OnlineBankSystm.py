def auth_user(func):
    def wrapper(user,*args,**kwargs):
        if not user.get("is_logged_in"):
            print("Access Denied! Please Log in First.")
            return
        return func(user,*args,**kwargs)
    return wrapper

def transaction_history(transactions):
    for txn in transactions[-5:]:
        yield txn

@auth_user
def process_transaction(user,amount):
    print(user.get("name") ," has Successfuly his transaction of amount Rs: ",amount)
    
if __name__ == "__main__":
    
    user = {"name": "Manish", "is_logged_in": True}

    transactions = [20,-120,300,-100]

    process_transaction(user,230)

    for txn in transaction_history(transactions):
        print(txn)