class User:

    def __init__(self, user_id, username): #Whenever a new object is created with the Class, the init automatically runs on it
        print("New user being created...")
        self.id = user_id
        self.username = username
        self.followers = 0 #Providing a default value to the object, can be modified later
        self.following = 0

    def follow(self, user):
        user.followers += 1
        self.following += 1

user_1 = User("001","Joe")
user_2 = User("002","Jake")

user_1.follow(user_2)
print(user_2.followers)