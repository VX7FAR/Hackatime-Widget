import keyring

def store_credentials():
    keyring.set_password(
        "HackatimeExtension", "username", "VEX7FAR"
    )

    keyring.set_password(
        "HackatimeExtension", "api", open("api.txt", "r").readline()
    )