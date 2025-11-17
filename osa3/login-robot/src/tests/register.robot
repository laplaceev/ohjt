*** Settings ***
Resource  resource.robot
Test Setup  Create User And Input Login Command

*** Test Cases ***
Register With Valid Username And Password
    Input Credentials  jaalle  kalle123
    Output Should Contain  New user registered 

Register With Already Taken Username And Valid Password
    Input Credentials  kalle  kalle123
    Output Should Contain  User with username kalle already exists

Register With Too Short Username And Valid Password
    Input Credentials  ka  kalle123
    Output Should Contain  Username must be at least 3 characters long

Register With Enough Long But Invalid Username And Valid Password
    Input Credentials  Kallea  kalle123
    Output Should Contain  Username must consist of letters a-z only

Register With Valid Username And Too Short Password
    Input Credentials  jallet  kalle2
    Output Should Contain  Password must be at least 8 characters long

Register With Valid Username And Long Enough Password Containing Only Letters
    Input Credentials  olli  kallemoi
    Output Should Contain  Password must not contain only letters

*** Keywords ***
Create User And Input Login Command
    Create User  kalle  kalle123
    Input New Command
    