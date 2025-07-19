import firebase_admin
from firebase_admin import credentials, messaging

from app.core.config import PATH_TO_SERVICE_ACC_KEY

cred = credentials.Certificate(PATH_TO_SERVICE_ACC_KEY)
firebase_admin.initialize_app(cred)


def send_notification(fcm_token: str, title: str, body: str, payload=None):
    try:
        print(f"Sending to token: {fcm_token}")
        message = messaging.Message(
            notification=messaging.Notification(title=title, body=body),
            data=payload,
            token=fcm_token,
        )
        response = messaging.send(message)
        print("succesfully sent notification: ", response)
        return response
    except Exception as e:
        print("error sending notif: ", e)
        return None
