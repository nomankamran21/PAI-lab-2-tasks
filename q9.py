config = (
    ("app_name", "Portal"),
    ("version", "2.1.0"),
    ("environments", ("dev", "staging", "prod")),
    ("db_host", "localhost")
)

print("Application Configuration:")
for key, value in config:
    print(f"{key}: {value}")

try:
    config[1] = ("version", "3.0.0")
except TypeError as e:
    print("\nAttempted modification failed as expected!")
    print("Error:", e)