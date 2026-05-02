import requests


def send_telegram_message(message):

    bot_token = "8719538433:AAEF5N5ln6DHPCAjaNgPd-uTarojGytfVmA"
    chat_id = "6316140548"

    url = f"https://api.telegram.org/bot8719538433:AAEF5N5ln6DHPCAjaNgPd-uTarojGytfVmA/sendMessage"

    payload = {
        "chat_id": chat_id,
        "text": message
    }

    response = requests.post(url, data=payload)
    

    print("Telegram Message Sent")
    print(response.text)