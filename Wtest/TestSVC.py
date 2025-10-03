import requests
import json


def send_whatsapp_message(phone_number, message, access_token, phone_number_id):
    """
    Envía un mensaje de WhatsApp usando la API de Facebook (WhatsApp Cloud API).
    Args:
        phone_number (str): Número de teléfono en formato internacional, ej: '5212345678901'
        message (str): Mensaje de texto a enviar
        access_token (str): Token de acceso de la API de Facebook
        phone_number_id (str): ID del número de teléfono de WhatsApp Business
    """
    #url = f"https://graph.facebook.com/v22.0/{phone_number_id}/messages"
   
    url = f"https://9k3ked.api-us.infobip.com/whatsapp/1/message/text"
    bolvalue = True
    headers = {
        "Authorization": "App 200f40ace2da376bd2b0f63920e0edcf-fe8f301a-27f0-4937-a9f9-05a2b27304ec",
        "Content-Type": "application/json",
        'Accept': 'application/json'
    }

    payload = {
        "from": "+5215519460503",
        "to": "+5215539012417",
        "messageId": "a28dd97c-1ffb-4fcf-99f1-0b557ed381da",
        "content": {
            "text": "Enviando mensaje desde python"
        },
        "callbackData": "Callback data",
        "notifyUrl": "https://www.example.com/whatsapp",
        "urlOptions": {
            "shortenUrl": bolvalue,
            "trackClicks": bolvalue,
            "trackingUrl": "https://example.com/click-report",
            "removeProtocol": bolvalue
        }
        }
    print (url)

    response = requests.post(url, headers=headers, data=json.dumps(payload))
    if response.status_code == 200:
        print("Solicitud exitosa. Respuesta:")
        print(response.json())
    else:
        print(f"Error al enviar mensaje: {response.status_code}")


   
# Ejemplo de uso (rellena con tus datos reales):
if __name__ == "__main__":
    PHONE_NUMBER = "5215539012417"  # Ejemplo: '5212345678901'
    MESSAGE = "Hola desde la API de WhatsApp!"
    ACCESS_TOKEN = "EAAUZBcBNxarsBPrK90xPPOMvVUDzzL14SFtzNWErV2dHNJks6EhjfzYTWPKMkZCBxUlZAznEID8duQreQ3HafiVVCzfqRHf38GVE2hZBEOg0c6lb1ViYDYAuJY1fdQZAAocKx65wOcSB2HLhuEWVm847AZBO4S9HF926WrAwsYOQmgg8n6HiKtC10TZAU3OaAchNfIN6rU8h0HCJyC9vK6yXYMl0uFmzBdFDZB6nuboTpgZDZD"
    PHONE_NUMBER_ID = "801797526351325" #Demo
    #PHONE_NUMBER_ID = "846744568516752" #Produccion
    send_whatsapp_message(PHONE_NUMBER, MESSAGE, ACCESS_TOKEN, PHONE_NUMBER_ID)
