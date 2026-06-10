from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

trip_data = {
    "goa": {
        "temperature": "29°C",
        "humidity": "75%",
        "best_season": "October-February"
    },
    "manali": {
        "temperature": "12°C",
        "humidity": "60%",
        "best_season": "November-February"
    }
}

@app.get("/trip/{city}/{days}", response_class=HTMLResponse)
def plan_trip(city: str, days: int):

    city = city.lower().strip()

    if city in trip_data:
        data = trip_data[city]
    else:
        data = {
            "temperature": "30°C",
            "humidity": "65%",
            "best_season": "All Seasons"
        }

    budget = days * 3000

    return f"""
    
    <html>

    <body style="
        font-family:Arial;
        background:linear-gradient(to right, blue, cyan);
        text-align:center;
        padding-top:50px;
    ">

        <div style="
            width:500px;
            margin:auto;
            background:white;
            padding:30px;
            border-radius:15px;
        ">

            <h1>✈ MyTrip Result</h1>

            <h2>📍 Destination : {city}</h2>

            <h2 style="color:red;">
                🌡 Temperature : {data["temperature"]}
            </h2>

            <h2 style="color:green;">
                💧 Humidity : {data["humidity"]}
            </h2>

            <h2 style="color:orange;">
                ☀ Season : {data["best_season"]}
            </h2>

            <h2 style="color:purple;">
                💰 Budget : ₹{budget}
            </h2>
           <button 
    onclick="window.history.back()"
    style="
        background:blue;
        color:white;
        padding:12px 25px;
        border:none;
        border-radius:8px;
        cursor:pointer;
        margin-top:20px;
    ">

    🏠 Home

</button>

        </div>
        <script>

    let message = `
        Welcome to My Trip.
        Destination is {city}.
        Temperature is {data["temperature"]}.
        Humidity is {data["humidity"]}.
        Best season is {data["best_season"]}.
        Estimated budget is {budget} rupees.
    `;

    let speech = new SpeechSynthesisUtterance(message);

    speech.rate = 1;
    speech.pitch = 1;
    speech.volume = 1;

    window.speechSynthesis.speak(speech);

</script>

    </body>

    </html>

    """