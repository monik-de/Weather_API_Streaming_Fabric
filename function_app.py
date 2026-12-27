# # import logging
# # import azure.functions as func
# # import requests
# # import json
# # from azure.eventhub import EventHubProducerClient, EventData
# # from azure.identity import DefaultAzureCredential
# # from azure.keyvault.secrets import SecretClient

# # app = func.FunctionApp()

# # @app.timer_trigger(schedule="*/30 * * * * *", arg_name="myTimer", run_on_startup=False,
# #               use_monitor=False) 
# # def weatherapifunction(myTimer: func.TimerRequest) -> None:
# #     if myTimer.past_due:
# #         logging.info('The timer is past due!')

# #     logging.info('Python timer trigger function executed.')


# #     # Event Hub configuration
 
# #     EVENT_HUB_NAME = "weatherstreamingeventhub"
# #     EVENT_HUB_NAMESPACE = "weatherstreamingnamespace.servicebus.windows.net" 
    
# #     # Initialize the Event Hub producer
# #     credential = DefaultAzureCredential()
# #     producer = EventHubProducerClient(
# #         fully_qualified_namespace=EVENT_HUB_NAMESPACE,
# #         eventhub_name=EVENT_HUB_NAME,
# #         credential=credential
# #     )

# #     # Function to send events to Event Hub
# #     def send_event(event):
# #         event_data_batch = producer.create_batch()
# #         event_data_batch.add(EventData(json.dumps(event)))
# #         producer.send_batch(event_data_batch)
    

# #     # Function to handle the API Response
# #     def handle_response(response):
# #         if response.status_code == 200:
# #             return response.json()
# #         else:
# #             raise Exception(f"Error: {response.status_code}, {response.text}")

# #     # Function to get current weather and air quality data
# #     def get_current_weather(base_url, api_key, location):
# #         current_weather_url = f"{base_url}/current.json"
# #         params = {
# #             "key": api_key,
# #             "q": location,
# #             "aqi": "yes"
# #         }
# #         response = requests.get(current_weather_url, params=params)
# #         return handle_response(response)
# #     # Function to get Forecast data
# #     # Function to get Forecast Data
# #     def get_forecast_weather(base_url, api_key, location, days):
# #         forecast_url = f"{base_url}/forecast.json"
# #         params = {
# #             "key": api_key,
# #             "q": location,
# #             "days": days,
# #         }
# #         response = requests.get(forecast_url, params=params)
# #         return handle_response(response)
# #     # Function to get Alerts
# #     def get_alerts(base_url, api_key, location):
# #         alerts_url = f"{base_url}/alerts.json"
# #         params = {
# #             "key": api_key,
# #             "q": location,
# #             "alerts": "yes"
# #         }
# #         response = requests.get(alerts_url, params=params)
# #         return handle_response(response)

# #     def flatten_data(current_weather, forecast_weather, alerts):
# #         location_data = current_weather.get("location", {})
# #         current = current_weather.get("current", {})
# #         condition = current.get("condition", {})
# #         air_quality = current.get("air_quality", {})
# #         forecast = forecast_weather.get("forecast", {}).get("forecastday", [])
# #         alert_list = alerts.get("alerts", {}).get("alert", [])
    
# #         flattened_data = {
# #             'name': location_data.get('name'),
# #             'region': location_data.get('region'),
# #             'country': location_data.get('country'),
# #             'lat': location_data.get('lat'),
# #             'lon': location_data.get('lon'),
# #             'localtime': location_data.get('localtime'),
# #             'temp_c': current.get('temp_c'),
# #             'is_day': current.get('is_day'),
# #             'condition_text': condition.get('text'),
# #             'condition_icon': condition.get('icon'),
# #             'wind_kph': current.get('wind_kph'),
# #             'wind_degree': current.get('wind_degree'),
# #             'wind_dir': current.get('wind_dir'),
# #             'pressure_in': current.get('pressure_in'),
# #             'precip_in': current.get('precip_in'),
# #             'humidity': current.get('humidity'),
# #             'cloud': current.get('cloud'),
# #             'feelslike_c': current.get('feelslike_c'),
# #             'uv': current.get('uv'),
# #             'air_quality': {
# #                 'co': air_quality.get('co'),
# #                 'no2': air_quality.get('no2'),
# #                 'o3': air_quality.get('o3'),
# #                 'so2': air_quality.get('so2'),
# #                 'pm2_5': air_quality.get('pm2_5'),
# #                 'pm10': air_quality.get('pm10'),
# #                 'us-epa-index': air_quality.get('us-epa-index'),
# #                 'gb-defra-index': air_quality.get('gb-defra-index')
# #             },
# #             'alerts': [
# #                 {
# #                     'headline': alert.get('headline'),
# #                     'severity': alert.get('severity'),
# #                     'description': alert.get('desc'),
# #                     'instruction': alert.get('instruction')
# #                 }
# #                 for alert in alert_list
# #             ],
# #             'forecast': [
# #                 {
# #                     'date': day.get('date'),
# #                     'maxtemp_c': day.get('day', {}).get('maxtemp_c'),
# #                     'mintemp_c': day.get('day', {}).get('mintemp_c'),
# #                     'condition': day.get('day', {}).get('condition', {}).get('text')
# #                 }
# #                 for day in forecast
# #             ]
# #         }
# #         return flattened_data
# #     # Fetch secret from Key Vault
# #     def get_secret_from_keyvault(vault_url, secret_name):
# #         credential = DefaultAzureCredential()
# #         secret_client = SecretClient(vault_url=vault_url, credential=credential)
# #         retrieved_secret = secret_client.get_secret(secret_name)
# #         return retrieved_secret.value
# #     # Main program
# #     def fetch_weather_data():
    
# #         base_url = "http://api.weatherapi.com/v1/"
# #         location = "Jersey city"  # You can replace with any city name based on your preference
# #     # Fetch the API key from Key Vault
# #         VAULT_URL = "https://kv-weather-streaming.vault.azure.net/"
# #         API_KEY_SECRET_NAME = "weatherapikey"
# #         weatherapikey = get_secret_from_keyvault(VAULT_URL, API_KEY_SECRET_NAME)
# #         # Get data from API
# #         current_weather = get_current_weather(base_url, weatherapikey, location)
# #         forecast_weather = get_forecast_weather(base_url, weatherapikey, location, 3)
# #         alerts = get_alerts(base_url, weatherapikey, location)
    
# #         # Flatten and merge data
# #         merged_data = flatten_data(current_weather, forecast_weather, alerts)
# #         # sending the weather data to the event hub
# #         send_event(merged_data)
    
# #     # Calling the Main Program
# #     fetch_weather_data()



# import logging
# import azure.functions as func
# import requests
# import json
# from azure.eventhub import EventHubProducerClient, EventData
# from azure.identity import DefaultAzureCredential
# from azure.keyvault.secrets import SecretClient
 
 
# app = func.FunctionApp()
 
# @app.timer_trigger(schedule="*/30 * * * * *", arg_name="myTimer", run_on_startup=False,
#               use_monitor=False)
# def weatherapifunction(myTimer: func.TimerRequest) -> None:
#     if myTimer.past_due:
#         logging.info('The timer is past due!')
 
#     logging.info('Python timer trigger function executed.')
 
 
#     # Event Hub configuration
 
#     EVENT_HUB_NAME = "weatherstreamingeventhub"
 
#     EVENT_HUB_NAMESPACE = "weatherstreamingnamespace.servicebus.windows.net"
 
#     # Uses Managed Identity of Function App
#     credential = DefaultAzureCredential()
 
#     # Initialize the Event Hub producer
#     producer = EventHubProducerClient(
#         fully_qualified_namespace=EVENT_HUB_NAMESPACE,
#         eventhub_name=EVENT_HUB_NAME,
#         credential=credential
#     )    
 
   
#     # Function to send events to Event Hub
#     def send_event(event):
#         event_data_batch = producer.create_batch()
#         event_data_batch.add(EventData(json.dumps(event)))
#         producer.send_batch(event_data_batch)
 
 
 
#     # Function to handle the API response
#     def handle_response(response):
#         if response.status_code == 200:
#             return response.json()
#         else:
#             return f"Error: {response.status_code}, {response.text}"
 
#     # Function to get current Weather and Air Quality Data
#     def get_current_weather(base_url, api_key, location):
#         current_weather_url = f"{base_url}/current.json"
#         params = {
#             'key' : api_key,
#             'q' : location,
#             'aqi' : 'yes'
#         }
#         response = requests.get(current_weather_url, params = params)
#         return handle_response(response)
 
#     # Function to get Forecast Data
#     def get_forecast_weather(base_url, api_key, location, days):
#         forecast_url = f"{base_url}/forecast.json"
#         params = {
#             'key' : api_key,
#             'q' : location,
#             'days' : days
#         }
#         response = requests.get(forecast_url, params = params)
#         return handle_response(response)
 
#     # Function to get Alerts
#     def get_alerts(base_url, api_key, location):
#         alerts_url = f"{base_url}/alerts.json"
#         params = {
#             'key' : api_key,
#             'q' : location,
#             'alerts' : 'yes'
#         }
#         response = requests.get(alerts_url, params = params)
#         return handle_response(response)
 
#     # # Function to get Sport Data
#     # def get_sport(base_url, api_key, location):
#     #     sport_url = f"{base_url}/sport.json"
#     #     params = {
#     #         'key' : api_key,
#     #         'q' : location
#     #     }
#     #     response = requests.get(sport_url, params = params)
#     #     return handle_response(response)
 
 
 
#     # Flatten and Merge the Data
#     def flatten_data(current_weather, forecast_weather, alerts):
#         location_data = current_weather.get("location", {})
#         current = current_weather.get("current", {})
#         condition = current.get("condition", {})
#         air_quality = current.get("air_quality", {})
#         forecast = forecast_weather.get("forecast", {}).get("forecastday", [])
#         alert_list = alerts.get("alerts", {}).get("alert", [])
 
#         flattened_data = {
#             'name': location_data.get('name'),
#             'region': location_data.get('region'),
#             'country': location_data.get('country'),
#             'lat': location_data.get('lat'),
#             'lon': location_data.get('lon'),
#             'localtime': location_data.get('localtime'),
#             'temp_c': current.get('temp_c'),
#             'is_day': current.get('is_day'),
#             'condition_text': condition.get('text'),
#             'condition_icon': condition.get('icon'),
#             'wind_kph': current.get('wind_kph'),
#             'wind_degree': current.get('wind_degree'),
#             'wind_dir': current.get('wind_dir'),
#             'pressure_in': current.get('pressure_in'),
#             'precip_in': current.get('precip_in'),
#             'humidity': current.get('humidity'),
#             'cloud': current.get('cloud'),
#             'feelslike_c': current.get('feelslike_c'),
#             'uv': current.get('uv'),
#             'air_quality': {
#                 'co': air_quality.get('co'),
#                 'no2': air_quality.get('no2'),
#                 'o3': air_quality.get('o3'),
#                 'so2': air_quality.get('so2'),
#                 'pm2_5': air_quality.get('pm2_5'),
#                 'pm10': air_quality.get('pm10'),
#                 'us-epa-index': air_quality.get('us-epa-index'),
#                 'gb-defra-index': air_quality.get('gb-defra-index')
#             },
#             'alerts': [
#                 {
#                     'headline': alert.get('headline'),
#                     'severity': alert.get('severity'),
#                     'description': alert.get('desc'),
#                     'instruction': alert.get('instruction')
#                 }
#                 for alert in alert_list
#             ],
#             'forecast': [
#                 {
#                     'date': day.get('date'),
#                     'maxtemp_c': day.get('day', {}).get('maxtemp_c'),
#                     'mintemp_c': day.get('day', {}).get('mintemp_c'),
#                     'condition': day.get('day', {}).get('condition', {}).get('text')
#                 }
#                 for day in forecast
#             ]
#         }
#         return flattened_data
   
#     # Fetch secret from Key Vault
#     def get_secret_from_keyvault(vault_url, secret_name):
#         credential = DefaultAzureCredential()
#         secret_client = SecretClient(vault_url=vault_url, credential=credential)
#         retrieved_secret = secret_client.get_secret(secret_name)
#         return retrieved_secret.value
   
#     # Main program
#     def fetch_weather_data():
 
#         base_url = "http://api.weatherapi.com/v1/"
#         location = "Philadelphia"  # You can replace with any city name based on your preference
 
   
#         # Fetch the API key from Key Vault
#         VAULT_URL = "https://kv-weather-streaming.vault.azure.net/"
#         API_KEY_SECRET_NAME = "weatherapikey"
#         weatherapikey = get_secret_from_keyvault(VAULT_URL, API_KEY_SECRET_NAME)
 
#         # Get data from API
#         current_weather = get_current_weather(base_url, weatherapikey, location)
#         forecast_weather = get_forecast_weather(base_url, weatherapikey, location, 3)
#         alerts = get_alerts(base_url, weatherapikey, location)
 
#         # Flatten and merge data
#         merged_data = flatten_data(current_weather, forecast_weather, alerts)
#         # print("Weather Data:", json.dumps(merged_data, indent=3))
 
 
#         # Sending the merged Weather data to Eventhub
#         send_event(merged_data)
 
#     # Calling the Main Program
#     fetch_weather_data()
 

import logging
import json
import requests
import azure.functions as func
from azure.eventhub import EventHubProducerClient, EventData
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient

app = func.FunctionApp()

EVENT_HUB_NAME = "weatherstreamingeventhub"
EVENT_HUB_NAMESPACE = "weatherstreamingnamespace.servicebus.windows.net"
VAULT_URL = "https://kvweatherstreaming.vault.azure.net/"
API_KEY_SECRET_NAME = "weatherapikey"
BASE_URL = "https://api.weatherapi.com/v1"
LOCATION = "Philadelphia"


def get_secret(credential):
    client = SecretClient(vault_url=VAULT_URL, credential=credential)
    return client.get_secret(API_KEY_SECRET_NAME).value


def call_api(endpoint, params):
    response = requests.get(f"{BASE_URL}/{endpoint}", params=params, timeout=10)
    if response.status_code != 200:
        raise Exception(f"Error: {response.status_code}, {response.text}")
    return response.json()


def flatten_data(current_weather, forecast_weather, alerts):
    location = current_weather.get("location", {})
    current = current_weather.get("current", {})
    condition = current.get("condition", {})
    air = current.get("air_quality", {})
    forecast = forecast_weather.get("forecast", {}).get("forecastday", [])
    alert_list = alerts.get("alerts", {}).get("alert", [])

    data = {key: location.get(key) for key in
            ["name", "region", "country", "lat", "lon", "localtime"]}
    data.update({key: current.get(key) for key in
                 ["temp_c", "is_day", "wind_kph", "wind_degree", "wind_dir",
                  "pressure_in", "precip_in", "humidity", "cloud",
                  "feelslike_c", "uv"]})
    data["condition_text"] = condition.get("text")
    data["condition_icon"] = condition.get("icon")
    data["air_quality"] = {key: air.get(key) for key in
                           ["co", "no2", "o3", "so2", "pm2_5", "pm10",
                            "us-epa-index", "gb-defra-index"]}
    data["alerts"] = [
        {
            "headline": a.get("headline"),
            "severity": a.get("severity"),
            "description": a.get("desc"),
            "instruction": a.get("instruction"),
        }
        for a in alert_list
    ]
    data["forecast"] = [
        {
            "date": d.get("date"),
            "maxtemp_c": d.get("day", {}).get("maxtemp_c"),
            "mintemp_c": d.get("day", {}).get("mintemp_c"),
            "condition": d.get("day", {}).get("condition", {}).get("text"),
        }
        for d in forecast
    ]
    return data


@app.timer_trigger(schedule="*/30 * * * * *", arg_name="myTimer",
                   run_on_startup=False, use_monitor=False)
def weatherapifunction(myTimer: func.TimerRequest) -> None:
    logging.info("Weather function started.")

    credential = DefaultAzureCredential()
    api_key = get_secret(credential)
    params = {"key": api_key, "q": LOCATION}

    current = call_api("current.json", {**params, "aqi": "yes"})
    forecast = call_api("forecast.json", {**params, "days": 3})
    alerts = call_api("alerts.json", params)

    producer = EventHubProducerClient(
        fully_qualified_namespace=EVENT_HUB_NAMESPACE,
        eventhub_name=EVENT_HUB_NAME,
        credential=credential,
    )
    with producer:
        batch = producer.create_batch()
        batch.add(EventData(json.dumps(flatten_data(current, forecast, alerts))))
        producer.send_batch(batch)

    logging.info("Weather data sent to Event Hub.")