import happybase

def get_connection():
    return happybase.Connection("localhost", port=9090)