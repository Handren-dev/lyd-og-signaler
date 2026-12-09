import numpy as np
import wave

def lag_tone(antall_sekunder, antall_svingninger_i_sekundet):
    lyd = []
    for i in range(int(44100 * antall_sekunder)):
        lyd.append(16000 * (1 + np.sin(antall_svingninger_i_sekundet * i/44100 * 2 * np.pi)))
    return lyd

def skriv_lyd_til_fil(data, sample_rate, filnavn):
    # tatt fra https://stackoverflow.com/a/64376061
    audio = np.array([data, data]).T
    audio = audio.astype("<h")
    with wave.open(filnavn, "w") as f:
        f.setnchannels(2)
        f.setsampwidth(2)
        f.setframerate(sample_rate)
        f.writeframes(audio.tobytes())

skriv_lyd_til_fil(lag_tone(3, 440), 44100, "filnavn.wav")

#Vi åpner først filen og iterer gjennom elementene med en for-løkke. Vi splitter hvert element, og den første delen av elementet er bokstavene i ordboken noter, mens den andre delen av elementene er tiden, så vi gjør tiden om til en float. den første delen av elementet(bokstaven) konverterer vi om til frekvensen ved hjelp av en if-statement og ordboken noter. deretter appender vi hvert element(frekvens og tid) i form av en liste i en annen tom liste.
def les_sang_fra_fil(fil):
    noter = {
    "A": 440,
    "G": 392,
    "F": 349,
    "E": 330,
    "D": 294,
    "B": 247,
    "C": 261,
    "-": 0
}
    liste = []
    with open(fil) as fil:
        for i in fil:
            i = i.split()
            i[1] = float(i[1])
            if i[0] in noter:
                i[0] = noter[i[0]]
            liste.append(list(i))
        return liste

print(les_sang_fra_fil("noter_lyd.txt"))

#vi lager først en tom liste. Deretter bruker vi en for-løkke hvor vi itererer over begge indexene i hvert av de individuelle listene i "les_sang_fra_fil" funksjonen, første index er "frekvens" andre er "tid". Deretter bruker extender vi resultatet av "lag_tone" funksjoenen inn i den tomme lista. extend løser opp hvert av de individuelle listene. Deretter returnerer vi den nye lista vi hard lagd. 
def lag_sang_fra_noter():
    liste_sang = []
    for frekvens,tid in les_sang_fra_fil("noter_lyd.txt"):
         liste_sang.extend(lag_tone(tid,frekvens))
    return liste_sang

skriv_lyd_til_fil(lag_sang_fra_noter(),44100,"sangen.wav")

#"komplett_lyd" er resultatet av lag_sang_fra_noter. Deretter lager vi en tom liste. vi setter i lik 1. Deretter itererer vi gjennom komplett_lyd og omgjør hvert frekvens til frekvensen ganget med i. og etter løkka subtrakter vi fra i med 0.0000018. 
def fade_ut():
    komplett_lyd = lag_sang_fra_noter()
    samling_lyd_fade = []
    i = 1
    for frekvens in komplett_lyd:
        frekvens = frekvens * i
        samling_lyd_fade.append(frekvens)
        i -= 0.0000018
    return samling_lyd_fade

skriv_lyd_til_fil(fade_ut(),44100,"fade_ut.wav")

#"lyd_liste" er resultatet lag_sang_fra_noter(). Vi bruker deretter en for-løkke for å iterere gjennom hvert verdi i lyd_liste. Dersom verdien er mindre enn 16000 setter vi den verdien til 0. Ellers dersom verdien er større enn 16000 setter vi verdien til 32000, og tilslutt returnerer vi lyd_liste. 
def forenkle_lyd():
    lyd_liste = lag_sang_fra_noter()
    for verdi in lyd_liste:
        if verdi < 16000:
            verdi = 32000
        else:
            if verdi > 16000:
                verdi = 32000
    return lyd_liste

skriv_lyd_til_fil(forenkle_lyd(),44100,"forenklet.wav")


