from cryptography.fernet import Fernet

from planner import settings


def encrypt(text):
    return Fernet(settings.FERNET_KEY).encrypt(text.encode())


def decrypt(token):
    return Fernet(settings.FERNET_KEY).decrypt(token).decode()
