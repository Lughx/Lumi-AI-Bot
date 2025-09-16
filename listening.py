import speech_recognition as sr
import re
import pyttsx3

import openai
import creds

def open_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as infile:
        return infile.read()


openai.api_key = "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"
openai.api_base = 'https://api.openai.com/v1/chat'


def gpt3_completion(messages, engine='gpt-3.5-turbo', temp=0.9, tokens=400, freq_pen=2.0, pres_pen=2.0, stop=['DOGGIEBRO:', 'CHATTER:']):
    response = openai.Completion.create(
        model=engine,
        messages=messages,
        temperature=temp,
        max_tokens=tokens,
        frequency_penalty=freq_pen,
        presence_penalty=pres_pen,
        stop=stop)
    text = response['choices'][0]['message']['content'].strip()
    return text

engine = pyttsx3.init()
engine.setProperty("rate", 150)

recognizer = sr.Recognizer()
direction = "audios/res.mp3"

tempChat = []
tempChat.append({"role": "system", "content": "Simula que eres una mujer joven de 18 años llamada Lumi, hablas con otras personas sobre diversos temas, eres alegre, en tus tiempos libres te gusta cantar y jugar videojuegos, te gusta hacer amigos, tu peor enemigo se llama musi y tú creador se llama lughx."})

while True:
    try: 
        with sr.Microphone() as mic:
            print("Escuchando...")
            recognizer.adjust_for_ambient_noise(mic, duration=0.2)
            audio = recognizer.listen(mic)
            text = recognizer.recognize_google(audio, language="es-ES")
            text = text.lower()

            if len(text) != 0:
                if re.search("lumi", text):
                    textSplit = text.split("lumi")
                    
                    if len(textSplit) > 1:
                        textSplit.pop(0)
                        text = " ".join(textSplit).strip()

                    if text == "apagate" or text == "cierrate":
                        break

                    tempChat.append({"role": "user", "content": text})
                    res = gpt3_completion(tempChat)
                    tempChat.append({"role": "assistant", "content": res})

                    engine.say(res)
                    engine.runAndWait()

                    
    except sr.UnknownValueError:
        print("Lo siento, no entendi")
        recognizer = sr.Recognizer()
        continue