from flask import Flask, request, Response
from cryptography.fernet import Fernet
import os
import time

app = Flask(__name__)
keyDir = "keyapp"
keyFile = os.path.join(keyDir, "secret.key")
timeFile = os.path.join(keyDir, "created.txt")

def saveKey(newKey):
    if not os.path.exists(keyDir):
        os.makedirs(keyDir)
    if os.path.exists(keyFile):
        os.remove(keyFile)
    with open(keyFile, "wb") as file:
        file.write(newKey)
    with open(timeFile, "w") as file:
        file.write(str(time.time()))

def loadKey():
    if not os.path.exists(keyFile):
        return None
    with open(keyFile, "rb") as file:
        return file.read()

def getKeyTimestamp():
    if not os.path.exists(timeFile):
        return None
    with open(timeFile, "r") as file:
        return file.read()

@app.route("/isAlive", methods=["GET"])
def isAlive():
    return Response("hello I’m working", mimetype="text/plain")

@app.route("/createKey", methods=["POST"])
def createKey():
    try:
        newKey = Fernet.generate_key()
        saveKey(newKey)
        return Response("success: key created", mimetype="text/plain")
    except Exception as erorrD:
        return Response(f"error: {str(erorrD)}", mimetype="text/plain")

@app.route("/whenCreated", methods=["GET"])
def whenCreated():
    ts = getKeyTimestamp()
    if not ts:
        return Response("no key created, please call createKey", mimetype="text/plain")
    return Response(f"key created at timestamp: {ts}", mimetype="text/plain")

@app.route("/encrypt", methods=["POST"])
def encrypt():
    key = loadKey()
    if not key:
        return Response("no key created, please call createKey", mimetype="text/plain")
    text = request.data.decode()
    fern = Fernet(key)
    encrypted = fern.encrypt(text.encode())
    return Response(encrypted.decode(), mimetype="text/plain")

@app.route("/decrypt", methods=["POST"])
def decrypt():
    key = loadKey()
    if not key:
        return Response("no key created, please call createKey", mimetype="text/plain")
    encrypted = request.data.decode()
    fern = Fernet(key)
    try:
        decrypted = fern.decrypt(encrypted.encode())
        return Response(decrypted.decode(), mimetype="text/plain")
    except Exception as errorD:
        return Response(f"error: {str(errorD)}", mimetype="text/plain")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
