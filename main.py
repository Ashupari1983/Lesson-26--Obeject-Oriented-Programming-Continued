class abc :

    def __init__(self):
        print("Currently inside the Constructor.")

    def __del__(self):
        print("Currently inside the Destructor.")

def create_obj():
    print("Currently inside the 'create_obj' function.")
    obj = abc()
    print("The obj has been created successfully.")
    return obj

print("The programme is starting.")
ob = create_obj()
print("The programme has been completed without error, shutting down.")