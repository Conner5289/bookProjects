import speech_recognition as sr

speech = sr.Recognizer()
while True:
    print("Listening..")
    inp = ""
    with sr.Microphone(6) as source:
        speech.adjust_for_ambient_noise(source)
        try:
            audio = speech.listen(source)
            inp = speech.recognize_google(audio)
        except sr.UnknownValueError:
            pass
        except sr.WaitTimeoutError:
            pass
    print(f"{inp}")
    if inp == "stop":
        print("done")
        break
