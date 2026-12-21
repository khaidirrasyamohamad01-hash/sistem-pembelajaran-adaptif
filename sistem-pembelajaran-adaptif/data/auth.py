import pandas as pd
import os

FILE = "data/users.csv"

def _load():
    if not os.path.exists(FILE):
        df = pd.DataFrame(columns=["username", "password"])
        df.to_csv(FILE, index=False)
        return df
    return pd.read_csv(FILE)

def cek_login(username, password):
    df = _load()
    cocok = df[(df["username"] == username) & (df["password"] == password)]
    return len(cocok) > 0

def register(username, password):
    df = _load()
    if username in df["username"].values:
        return False, "Username sudah terdaftar"
    baru = pd.DataFrame([[username, password]], columns=["username", "password"])
    df = pd.concat([df, baru], ignore_index=True)
    df.to_csv(FILE, index=False)
    return True, "Register berhasil"