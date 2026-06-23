
from flask import Flask,request
app=Flask(__name__)

#GET

@app.route('/',methods=['GET'])
def index():
    return{"msg":"I got req"}

#POST

@app.route('/login',methods=['POST'])
def func_name():
    data=request.form
    print(data)
    print(data.get('username'))
    username=data.get('username')
    password=data.get('password')
    return{"msg":f"your usernmae is{username} and password is {password}"}


#PUT

@app.route('/update/<int:id>',methods=['PUT'])
def func_update(id):
    return{"msg":f"your id is{id}"}


#DELETE


@app.route('/del/<int:id>',methods=['DELETE'])
def func_delete(id):
    return{"msg":f"your id is{id}"}


if __name__=='__main__':
    app.run(host='127.0.0.1',port=8000,debug=True)


