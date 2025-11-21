name = "kevin"
event = "your achievement"

# String operations 
message = "Congratulations, " + name + "! "
# Concatenation
message += "You did great in " + event + "."
# More concatenation 
message = message.upper()
# Convert to uppercase
message = message.replace("ACHIEVEMENT","SUCCESS")
# Replace words 
print(message)
