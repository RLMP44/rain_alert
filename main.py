import requests
from twilio.rest import Client
import smtplib
from dotenv import load_dotenv
import os

load_dotenv()

OWM_Endpoint = os.getenv("OWM_Endpoint")
MY_LAT = os.getenv("MY_LAT")
MY_LONG = os.getenv("MY_LONG")
MY_EMAIL = os.getenv("MY_EMAIL")
MY_PASSWORD = os.getenv("MY_PASSWORD")
api_key = os.getenv("API_KEY")
account_sid = os.getenv("ACCOUNT_SID")
auth_token = os.getenv("AUTH_TOKEN")
PHONE = os.getenv("PHONE")
MY_PHONE = os.getenv("MY_PHONE")
TWILIO_NUM = os.getenv("TWILIO_NUM")
SECOND_EMAIL = os.getenv("SECOND_EMAIL")

parameters = {
    "lat": MY_LAT,
    "lon": MY_LONG,
    "appid": api_key,
    "exclude": "current,daily,minutely"
}
response = requests.get(url=OWM_Endpoint, params=parameters, verify=True)
response.raise_for_status()
data = response.json()

weather = data["weather"][0]["description"]
weather_code = data["weather"][0]["id"]
current_temp_kelvin = data["main"]["temp"]
high_of_kelvin = data["main"]["temp_max"]
low_of_kelvin = data["main"]["temp_min"]
current_temp_c = round(current_temp_kelvin - 273.15, 1)
low_of = round(low_of_kelvin - 273.15, 1)
high_of = round(high_of_kelvin - 273.15, 1)

# code if we could use the hourly forecast
# will_rain = False

# weather_slice = data["hourly"][:12]
# for hour_data in weather_slice:
#       condition_code = hour_data["weather"][0]["id"]
#        if int(condition_code) < 700:
#            will_rain = True

# if will_rain:
#   client = Client(account_sid, auth_token)
#   message = client.message \
#       .create(
#       body="Bring an umbrella, bitch. It's gonna rain.",
#       from=PHONE,
#       to=MY_PHONE
#   )
#   print(message.status)

print(data)
print(f"Current weather: {weather}\nHigh of: {high_of}\nLow of: {low_of}")
if weather_code < 700:
    client = Client(account_sid, auth_token)
    message = client.messages \
        .create(
        body="Bring an umbrella, bitch. It's gonna rain.",
        from_=TWILIO_NUM,  # number_received_via_twilio_here
        to=MY_PHONE
    )
    print(message.status)
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL, password=MY_PASSWORD)
        connection.sendmail(from_addr=MY_EMAIL,
                            to_addrs=SECOND_EMAIL,
                            msg="Subject: Bring an umbrella\n\nBring an umbrella, bitch. It's gonna rain.")

client = Client(account_sid, auth_token)
message = client.messages \
    .create(
    body=f"Hello, love. Here's today's weather!\nCurrent weather: {weather}\nHigh of: {high_of}\nLow of: {low_of}",
    from_=TWILIO_NUM,
    to=MY_PHONE
)

print(f"It is currently {current_temp_c} degrees")
