import sys

# Check if 4 values are given (movie, language, duration, ticket_price)
if len(sys.argv) == 5:
    movie = sys.argv[1]
    language = sys.argv[2]
    duration = sys.argv[3]
    ticket_price = sys.argv[4]
    print("User provided values:")
else:
    print("No input values - using default values")
    movie = "October"
    language = "Hindi"
    duration = "2hrs"
    ticket_price = "200"

print("----- Movie Details -----")
print("Movie Name   :", movie)
print("Language     :", language)
print("Duration     :", duration)
print("Ticket Price :", ticket_price)
print("-------------------------")
