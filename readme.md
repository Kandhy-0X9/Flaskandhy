# FLASK NOTES
URL: Is an address that points to a file or application on the server.
* (ex) https://www.w3schools.com/css/css3_animations.asp - points to w3schools css folder and animaton file.
* (ex) https://www.google.com/search?q=black+widow+spider - points to google search application and look for black widow spider file.

## Create venv
We need venv:
* to not disrupt any projects on this computer
* so our imports don't interfere with other python projects

Note: if `py -3 -m venv .venv` doesn't work, use `python3 -m venv .venv`

## Activate venv
In terminal `.venv\scripts\activate`

## Install flask
`pip install Flask python-dotenv`

## freese project libs
Take a snapshot of current libs for this project
* In terminal `pip freeze > requirements.txt`
* might have to close and reopen the file

## Run project
Terminal `flask run` then click on the link