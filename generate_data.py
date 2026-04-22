import pandas as pd
import random

rows = []

for _ in range(2000):   # generate 2000 users

    visits = random.randint(1, 10)
    cart_value = random.randint(100, 5000)
    time_on_page = random.randint(10, 500)

    device = random.choice([0,1])   # 0 = mobile, 1 = desktop
    user_type = random.choice([0,1]) # 0 = new, 1 = returning

    discount = random.choice([0,5,10,15,20,25,30])

    # simulate purchase behavior (this is key AI logic)
    score = 0

    score += visits * 0.2
    score += (cart_value / 1000)
    score += (time_on_page / 100)
    score += user_type * 1.5
    score += discount * 0.1

    if device == 1:
        score += 0.5  # desktop users buy more

    probability = score / 10

    purchased = 1 if random.random() < probability else 0

    rows.append([
        visits, cart_value, time_on_page,
        device, user_type, discount, purchased
    ])

df = pd.DataFrame(rows, columns=[
    "visits","cart_value","time_on_page",
    "device","user_type","discount","purchased"
])

df.to_csv("data/users.csv", index=False)

print("Large dataset created!")