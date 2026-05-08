from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = 'PASTE_YOUR_API_KEY_HERE'

@app.route('/')
def home():

    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():

    latitude = request.form['latitude']
    longitude = request.form['longitude']

    try:

        weather_url = (
            f'https://api.openweathermap.org/data/2.5/weather'
            f'?lat={latitude}&lon={longitude}'
            f'&appid={API_KEY}&units=metric'
        )

        response = requests.get(weather_url)

        weather_data = response.json()

        # Weather data
        real_temp = weather_data['main']['temp']

        humidity = weather_data['main']['humidity']

        wind_speed = weather_data['wind']['speed']

        clouds = weather_data['clouds']['all']

        # Rain probability estimation
        rain_probability = min(
            100,
            int((humidity * 0.6) + (clouds * 0.4))
        )

    except:

        real_temp = 30
        humidity = 60
        wind_speed = 5
        rain_probability = 40

    # Urban environmental parameters
    traffic = 65
    vegetation = 55
    building_density = 70

    # Urban heat adjustment
    urban_heat = (
        (traffic * 0.03)
        + (building_density * 0.02)
        - (vegetation * 0.025)
    )

    temp = round(real_temp + urban_heat, 2)

    # Risk classification
    if temp > 38:
        risk = 'Extreme Heat Risk 🔴'

    elif temp > 33:
        risk = 'High Heat Risk 🟠'

    else:
        risk = 'Moderate Heat Risk 🟢'

    # AI explanation
    explanation = []

    if traffic > 60:
        explanation.append(
            'Heavy traffic contributing to urban heat buildup.'
        )

    if vegetation < 60:
        explanation.append(
            'Limited vegetation reducing natural cooling.'
        )

    if building_density > 65:
        explanation.append(
            'Dense buildings trapping thermal energy.'
        )

    return render_template(
        'index.html',

        prediction=temp,

        risk=risk,

        humidity=humidity,

        wind_speed=wind_speed,

        rain_probability=rain_probability,

        traffic=traffic,

        vegetation=vegetation,

        building_density=building_density,

        explanation=explanation,

        real_temp=real_temp
    )

if __name__ == '__main__':
    app.run(debug=True)