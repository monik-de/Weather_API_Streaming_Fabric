# 🌦️ Weather API Streaming with Azure and Microsoft Fabric

## Overview

This project collects live weather data for Philadelphia and shows it in a Power BI dashboard. An Azure Function calls [WeatherAPI](https://www.weatherapi.com/) every 30 seconds and sends the result to Azure Event Hubs for use in Microsoft Fabric.

## Architecture Diagram

![Architecture diagram](architecture.png)

## Features

- **Automatic collection:** a timer trigger runs the function every 30 seconds.
- **Three kinds of data:** current weather with air quality, a 3-day forecast and weather alerts.
- **One clean event:** the three API responses are combined into a single JSON message.
- **Alerts:** KQL queries and Fabric Activator are used to send email alerts.
- **No keys in code:** the API key is read from Azure Key Vault, and Azure sign-in uses `DefaultAzureCredential`.

## Dashboard

![Weather dashboard](dashboard.png)

- Current temperature, "feels like", humidity, pressure, wind speed and UV
- Weather condition and air quality level
- Weather alerts
- Forecast with daily high and low temperatures
- History chart of past readings

### Real-time humidity report

![Real-time humidity report](realtime_humidity.png)

## Tech Stack

- **Source:** WeatherAPI
- **Compute:** Azure Functions (Python)
- **Security:** Azure Key Vault
- **Streaming:** Azure Event Hubs
- **Analytics:** Microsoft Fabric (Eventstream, Eventhouse with KQL, Activator)
- **Cost tracking:** Azure Cost Management
- **Reporting:** Power BI

## Project Structure

```
├── function_app.py                  # fetches weather and sends it to Event Hubs
├── host.json                        # Azure Functions settings
├── requirements.txt                 # Python packages
├── architecture.png                 # architecture diagram
├── weatherreport_dashboard.pbix     # Power BI dashboard
├── dashboard.png                    # dashboard screenshot
└── realtime_humidity.png            # real-time report screenshot
```

## Setup

1. Create a WeatherAPI key, an Event Hub, a Key Vault and a Function App.
2. Save the API key in Key Vault as a secret named `weatherapikey`.
3. Turn on the Function App's managed identity. Give it the **Key Vault Secrets User** and **Azure Event Hubs Data Sender** roles.
4. In `function_app.py`, change the Event Hub name, namespace, vault address and city to your own.
5. Deploy the function to the Function App.

## Author

**Moni**
