import pandas as pd
from flask import Flask, request, render_template, session , make_response, flash
app = Flask(__name__, template_folder='temp')
app.secret_key = 'change_this_to_a_random_secret_value' # Set a secret key for session management

@app.route('/')
def hello_world():
   return 'Hello World'
# -------------- url processor --------------
@app.route('/hello/<name>')
def hello_name(name):
   return f'Hello World {name}'   
# -------------- data type cast in url --------------  
@app.route('/add/<int:num1>/<int:num2>')
def add(num1,num2):
   return f'{num1} + {num2} = {num1 + num2}'   
# -------------- request params in url --------------  
@app.route('/handle_params_url')
def handleParam():
   if 'name' in request.args.keys() and 'age' in request.args.keys():
      name = request.args['name']
      age = request.args['age']
      return f'{name} {age}'
   else:
      return 'some things worrong'
# -------------- render html file List And dishnary --------------  
@app.route('/render_html_file')
def render_html_file():
   name = 'fazil'
   age = 31
   my_list = [1,2,3,4,5,6,7,8,9]
   dict = {'phy':50,'che':60,'maths':70}

   return render_template('index.html',name = name, age = age, my_list=my_list, dict=dict)
# -------------- request post method --------------  
@app.route('/form_submit', methods=['GET','POST'])
def form_submit():
   if request.method == 'GET':
      return render_template('form.html')
   elif request.method == 'POST':
      username = request.form.get('username')
      password = request.form.get('password')
      return f"Username: {username}, Password: {password}"
   else:
      return "request type not found"
# -------------- File upload  --------------  
@app.route('/file_upload_form', methods=['GET','POST'])
def file_upload_form():
   if request.method == 'GET':
      return render_template('fileUploadForm.html')
   elif request.method == 'POST':
      if 'file' not in request.files:
          return "No file selected"
      file = request.files['file']
      if file.content_type =='text/plain':
          return file.read().decode('utf-8')



      if file.filename == '':
          return "No file selected"
      # Process the uploaded file here
      return file.content_type
   else:
      return "request type not found"
# -------------- Session --------------  
@app.route('/set_session', methods=['GET'])
def set_session():
   session['name'] = 'fazil'
   session['age'] = 31
   return render_template('session.html',message='Session data set successfully')

@app.route('/get_session', methods=['GET'])
def get_session():
   name = session.get('name')
   age = session.get('age')
   return render_template('session.html', message='Session data retrieved', name=name, age=age)

@app.route('/clear_session', methods=['GET'])
def clear_session():
   session.clear()
   return render_template('session.html', message='Session data cleared')

# -------------- cookie --------------  
@app.route('/set_cookie', methods=['GET'])
def set_cookie():
   response = make_response(render_template('cookies.html', message='Cookie data set successfully'))
   response.set_cookie('name', 'fazil')
   response.set_cookie('age', '31')
   return response

@app.route('/get_cookie', methods=['GET'])
def get_cookie():
   name = request.cookies.get('name')
   age = request.cookies.get('age')
   return render_template('cookies.html', message='cookie data retrieved', name=name, age=age)

@app.route('/clear_cookie', methods=['GET'])
def clear_cookie():
   response = make_response(render_template('cookies.html', message='cookie data cleared'))
   response.set_cookie('name', '', expires=0)
   response.set_cookie('age', '', expires=0)
   return response

# -------------- flash messages --------------  
@app.route('/flash', methods=['GET'])
def set_flash():
   flash('This is sss a flash message!')
   return render_template('flash.html')

if __name__ == '__main__':
   app.run(host='127.0.0.1',port=8000,debug=True)