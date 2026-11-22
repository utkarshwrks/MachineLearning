# User Class
class User:
    def __init__(self, name):
        self.name = name

    def send_message(self, chatroom, text):
        message = Message(self.name, text)
        chatroom.add_message(message)


# Message Class
class Message:
    def __init__(self, sender, text):
        self.sender = sender
        self.text = text

    def display(self):
        print(f"{self.sender}: {self.text}")


# ChatRoom Class
class ChatRoom:
    def __init__(self, room_name):
        self.room_name = room_name
        self.users = []
        self.chat_history = []

    # User joins chatroom
    def join_user(self, user):
        self.users.append(user)
        print(f"{user.name} joined the chatroom")

    # User leaves chatroom
    def leave_user(self, user):
        self.users.remove(user)
        print(f"{user.name} left the chatroom")

    # Add message to chat history
    def add_message(self, message):
        self.chat_history.append(message)

    # View all messages
    def view_chat_history(self):
        print(f"\nChat History of {self.room_name}:")
        
        if len(self.chat_history) == 0:
            print("No messages yet")
        else:
            for msg in self.chat_history:
                msg.display()


# Example Usage
u1 = User("Utkarsh")
u2 = User("Rahul")

room = ChatRoom("Python Group")

# Users join
room.join_user(u1)
room.join_user(u2)

# Sending Messages
u1.send_message(room, "Hello Everyone!")
u2.send_message(room, "Hi Utkarsh!")

# View Chat History
room.view_chat_history()

# User leaves
room.leave_user(u2)