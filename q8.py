emails = [
    "ali@gmail.com", "sara@yahoo.com", "ali@gmail.com", "ahmed@gmail.com", "sara@yahoo.com",
    "zain@hotmail.com"
]

unique_emails_set = set(emails)
print("Unique emails (Set - unordered):", unique_emails_set)

unique_emails_ordered = list(dict.fromkeys(emails))
print("Unique emails (Ordered list):", unique_emails_ordered)