import numpy as np
import wave
import matplotlib.pyplot as plt
import pickle

def skriv_lyd_til_fil(lydliste,sample_rate):
    audio = np.array([lydliste, lydliste]).T
    audio = audio.astype("<h")
    with wave.open("hemmelig.wav", "w") as f:
        f.setnchannels(2)
        f.setsampwidth(2)
        f.setframerate(sample_rate)
        f.writeframes(audio.tobytes())

def les_lyd_fra_fil():
    lyd = pickle.load(open("kode.pickle", "rb"))
    return lyd

hemmelig_kode = les_lyd_fra_fil()

def fiks_lyd(lyd):

    gjennomsnitt_liste = []
    for verdi1 in range(1,len(lyd)-1):
        lyd[verdi1] = float(lyd[verdi1])
        if lyd[verdi1] >= 1380 or lyd[verdi1] <= -1380:
            gjennomsnitt = (lyd[verdi1-1] + lyd[verdi1+1])/2
            gjennomsnitt_liste.append(gjennomsnitt)

    total_gjennomsnitt = (sum(gjennomsnitt_liste))/len(gjennomsnitt_liste)
    for verdi2 in range(1,len(lyd)-1):
        lyd[verdi2] = float(lyd[verdi2])
        if abs(lyd[verdi2] - total_gjennomsnitt) > 1380:
            lyd[verdi2] = total_gjennomsnitt
    i = 1
    for verdi3 in range(120000,len(lyd)):
        lyd[verdi3] *= i
        i += 0.000013
    return lyd

skriv_lyd_til_fil(fiks_lyd(hemmelig_kode),64100)
plt.plot(fiks_lyd(hemmelig_kode))
plt.show()

