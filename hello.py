from flask import Flask, request, render_template
app = Flask(__name__, template_folder='temp')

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
# @app.route('/form_submit', methods=['GET','POST'])
# def render_html_file():
#    if request.method == 'GET':
#       return render_template('form.html')
#    elif request.method == 'POST':
#       username = request.form.get('username')
#       password = request.form.get('password')
#       return f"Username: {username}, Password: {password}"
#    else:
#       return "request type not found"


if __name__ == '__main__':
   app.run(host='127.0.0.1',port=8000,debug=True)