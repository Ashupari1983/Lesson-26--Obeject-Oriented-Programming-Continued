class upper:

    def __init__(self):
        self.message = ''

    def get_input(self):
        self.message = input('Please enter your input. ')

    def result(self):
        print("Your input in uppercase is, {}".format(self.message.upper()))

obj = upper()

obj.get_input()
obj.result()