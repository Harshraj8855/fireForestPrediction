import pandas as pd
import pickle
from flask import Flask,render_template,request,jsonify
from sklearn.preprocessing import StandardScaler

# Flask(__name__) creates a Flask application object.
application=Flask(__name__)
# Flask needs to know where your application is located-->Flask(__name__)
app=application

scaler_model=pickle.load(open('models/scaler.pkl','rb'))
ridge_model=pickle.load(open('models/ridge.pkl','rb'))

@app.route("/")
def index():
    return render_template('index.html')


@app.route('/predictdata',methods=['GET','POST'])
def predict_datapoint():
    if request.method=='POST':
        Temperature = float(request.form.get('Temperature'))
        RH = float(request.form.get('RH'))
        Ws = float(request.form.get('Ws'))
        Rain = float(request.form.get('Rain'))
        FFMC = float(request.form.get('FFMC'))
        DMC = float(request.form.get('DMC'))
        ISI = float(request.form.get('ISI'))
        Classes = float(request.form.get('Classes'))
        Region = float(request.form.get('Region'))

        new_data=scaler_model.transform([[Temperature,RH,Ws,Rain,FFMC,DMC,ISI,Classes,Region]])
        result=ridge_model.predict(new_data)

        return render_template('home.html',result=result[0])
    else:
        return render_template('home.html')


if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)




        