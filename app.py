from flask import Flask,render_template,request,url_for,redirect
from datetime import datetime   
app=Flask(__name__)
@app.route("/")
def home():
    sent=request.args.get('sent')
    name=request.args.get('name')
    return render_template("index.html",sent=sent,name=name)

@app.route('/contact',methods=['POST'])
def contact():
    name=request.form['NAME']
    message=request.form['msg']
    datet=datetime.now().strftime("%d-%m-%Y %I:%M:%p")
    with open('messages.txt','a',encoding='utf-8') as f:
        f.write(f"{name}:{message} | {datet}\n")
    return redirect(url_for('home',sent=1,name=name))
   

@app.route('/messages')
def message():
    with open('messages.txt','r',encoding='utf-8') as f:
        allmsg=f.readlines()
    cleared=request.args.get('cleared')
    return render_template('messages.html',all=allmsg,cleared=cleared) 

@app.route('/clear')
def clear():
    open('messages.txt', 'w').close()
    return redirect(url_for('message',cleared=1))
   
@app.route('/delete/<int:id>')
def delete_one(id):
    with open('messages.txt', 'r', encoding='utf-8') as f:
        ellam = f.readlines()
    # அந்த ஒரு Message-ஐ மட்டும் தூக்குறோம்
    if 0 <= id < len(ellam):
        ellam.pop(id)
    with open('messages.txt', 'w', encoding='utf-8') as f:
        f.writelines(ellam)
    #return render_template('messages.html',all=ellam)
    return redirect(url_for('message'))

if __name__=="__main__":
    app.run(debug=True)