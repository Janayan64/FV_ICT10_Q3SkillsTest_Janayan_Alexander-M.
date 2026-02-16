from pyscript import display, document

def account_creation(e):
    document.getElementById('output').innerHTML = " "

    username =  document.getElementById('username').value
    
    username_length = len(username)

    if username_length <7:
        display('Your username is too short. Add {7 - username_length} more characters to proceed', target='output')


    else:
        display('Account made', target='output')

    