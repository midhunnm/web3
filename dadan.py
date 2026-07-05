from flask import Flask,render_template,request
app=Flask(__name__)
@app.route('/sub')
def g():
    return render_template("sub.html")
@app.route('/subpost',methods=['POST'])
def subpost():
    a= request.form['a']
    b= request.form['b']
    c=int(a)-int(b)
    return str(c)

@app.route('/div')
def d():
    return render_template("div.html")
@app.route('/divpost',methods=['POST'])
def divpost():
    s= request.form['s']
    t= request.form['t']
    q=int(s)/int(t)
    return str(q)

@app.route('/mul')
def m():
    return render_template("mul.html")
@app.route('/mulpost',methods=['POST'])
def mulpost():
    g= request.form['g']
    h= request.form['h']
    i=int(g)*int(h)
    return str(i)

@app.route('/large')
def e():
    return render_template("large.html")
@app.route('/larpost',methods=['POST'])
def larpost():
    x= request.form['x']
    y= request.form['y']
    z= request.form['z']
    if  int(x)>int(y) and int(x)>int(z):
        return x
    elif int(y)>int(z):
        return y
    else:
        return z
    
@app.route('/small')
def j():
    return render_template("small.html")
@app.route('/smapost',methods=['POST'])
def smapost():
    x= request.form['x']
    y= request.form['y']
    z= request.form['z']
    if  int(x)<int(y) and int(x)<int(z):
        return x
    elif int(y)<int(z):
        return y
    else:
        return z
app.run(port=3000)
