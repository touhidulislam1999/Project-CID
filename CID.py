import serial
import winsound
import time

PORT = "COM3"
BAUD = 9600
WAV_PATH = r"C:\Users\User\Desktop\Pakar Sale Ko.wav"

ser = serial.Serial(PORT, BAUD, timeout=1)
time.sleep(2)

print("Listening from Arduino...")

playing = False

while True:
    data = ser.readline().decode(errors="ignore").strip()
    if not data:
        continue

    # If Arduino is sending opposite, flip meaning here:
    if data == "THIEF" and not playing:
        print("THIEF -> \nOI AMRA RAB....DORJA KHUL HALARPO...!")
        winsound.PlaySound(WAV_PATH, winsound.SND_FILENAME | winsound.SND_LOOP | winsound.SND_ASYNC)
        playing = True

    elif data == "SAFE" and playing:
        print("SAFE ->YOU CAN GO FOR A DATE")
        winsound.PlaySound(None, winsound.SND_PURGE)
        playing = False
