# Task 12: Set Difference

subscribers = {
    "a@gmail.com",
    "b@gmail.com",
    "c@gmail.com",
    "d@gmail.com"
}

customers = {
    "b@gmail.com",
    "c@gmail.com",
    "e@gmail.com",
    "f@gmail.com"
}

subscribers_only = subscribers - customers
customers_only = customers - subscribers

print("Subscribers Without Purchase:", subscribers_only)
print("Customers Without Subscription:", customers_only)
