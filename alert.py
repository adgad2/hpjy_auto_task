import winsound

def notify(msg):
    print(msg)
    winsound.Beep(2000, 500)
