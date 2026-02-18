import json
import time
from templates import render_template

def home_controller(method, path, headers, body):
    content = render_template('home.html', title='Home Page', content='Welcome to my website!')
    return 200, {'Content-Type': 'text/html'}, content.encode()

def about_controller(method, path, headers, body):
    content = render_template('about.html', title='About Us', content='This is a simple HTTP server built from scratch.')
    return 200, {'Content-Type': 'text/html'}, content.encode()

def time_controller(method, path, headers, body):
    current_time = time.strftime('%Y-%m-%d %H:%M:%S')
    data = {'time': current_time}
    return 200, {'Content-Type': 'application/json'}, json.dumps(data).encode()

def echo_controller(method, path, headers, body):
    try:
        body_str = body.decode('utf-8')
    except:
        body_str = str(body)
    data = {'data': body_str}
    return 200, {'Content-Type': 'application/json'}, json.dumps(data).encode()