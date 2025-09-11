import random
import string

class Crystal:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self.items.pop(0)

    def size(self):
        return len(self.items)

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self.items[0]

# Generate a random filename
def generate_random_filename(length=10):
    letters = string.ascii_lowercase
    random_name = ''.join(random.choice(letters) for i in range(length))
    return f"{random_name}.py"

# Save the class to a file with a random name
filename = generate_random_filename()
with open(filename, 'w') as file:
    # Writing the class definition to the file
    file.write('import random\\nimport string\\n\\nclass Crystal:\\n    def __init__(self):\\n        self.items = []\\n\\n    def is_empty(self):\\n        return len(self.items) == 0\\n\\n    def enqueue(self, item):\\n        self.items.append(item)\\n\\n    def dequeue(self):\\n        if self.is_empty():\\n            raise IndexError("dequeue from empty queue")\\n        return self.items.pop(0)\\n\\n    def size(self):\\n        return len(self.items)\\n\\n    def peek(self):\\n        if self.is_empty():\\n            raise IndexError("peek from empty queue")\\n        return self.items[0]\\n')

print(f"Class Crystal saved to {filename}")