#Импорт
from flask import Flask, render_template


app = Flask(__name__)

def result_calculate(size, lights, device, lamps):
    #Переменные для энергозатратности приборов
    home_coef = 100
    light_coef = 0.04
    devices_coef = 5   
    electro = lamps / 10
    return size * home_coef + lights * light_coef + device * devices_coef + electro

#Первая страница
@app.route('/')
def index():
    return render_template('index.html')

#Вторая страница
@app.route('/<size>')
def lights(size):
    return render_template(
                            'lights.html', 
                            size=size
                           )

#Третья страница
@app.route('/<size>/<lights>')
def electronics(size, lights):
    return render_template(
                            'electronics.html',
                            size = size, 
                            lights = lights                           
                           )

@app.route('/<size>/<lights>/<lamps>')
def lamps(size, lights, lamps):
    return render_template(
                            'lamps.html',
                            size = size, 
                            lights = lights, 
                            lamps = lamps                          
                           )

#Расчет
@app.route('/<size>/<lights>/<lamps>/<device>')
def end(size, lights, device, lamps):
    return render_template('end.html', 
                            result=result_calculate(int(size),
                                                    int(lights), 
                                                    int(device),
                                                    int(lamps)
                                                    )
                        )
app.run(debug=True)
