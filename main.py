from pyscript import document, display

def sign_up(e):
    username = document.getElementById("username").value
    password = document.getElementById("password").value #gets the values from the input username and password
    output = document.getElementById("output") #output variable to display the output in the div with id output

    if len(username) < 7: #following block of code checks the inputs if it meets the requirements to sign up into an account
        output.innerHTML = "<p style='color: red;'>Username must be at least 7 characters long.</p>"
    elif len(password) < 10:
        output.innerHTML = "<p style='color: red;'>Password must be at least 10 characters long.</p>"
    elif not any(char.isalpha() for char in password):
        output.innerHTML = "<p style='color: red;'>Password must contain at least one letter.</p>"
    elif not any(char.isdigit() for char in password):
        output.innerHTML = "<p style='color: red;'>Password must contain at least one number.</p>"
    else:

        output.innerHTML = "<p style='color: green;'>Account created successfully!</p>"
