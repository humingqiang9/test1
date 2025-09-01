import random
import string

chars = string.ascii_lowercase + string.digits
filename = ''.join(random.choice(chars) for _ in range(10))
print(filename + ".py")