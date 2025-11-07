# gizle.py

import numpy as np
from scipy.io import wavfile
from utils import metin_to_binary, dosya_oku

def lsb_gizle(ornekler, veri_binary):
    yeni_ornekler = np.copy(ornekler)

    if len(veri_binary) > len(ornekler):
        raise ValueError("Gizli veri, ses dosyasına sığmıyor!")

    for i in range(len(veri_binary)):
        yeni_ornekler[i] = (ornekler[i] & ~1) | int(veri_binary[i])  # LSB'yi değiştir

    return yeni_ornekler

def gizle(wav_yolu, cikti_yolu, gizli_veri_yolu):
    # 1. Ses dosyasını oku
    oran, ornekler = wavfile.read(wav_yolu)

    # Stereo ise mono yap (tek kanal)
    if len(ornekler.shape) > 1:
        ornekler = ornekler[:, 0]

    # 2. Gizli veriyi oku ve binary'e çevir
    gizli_metin = dosya_oku(gizli_veri_yolu)
    veri_binary = metin_to_binary(gizli_metin)
    veri_binary += '1111111111111110'  # Sonu belirten işaret (özel bit deseni)

    # 3. Veriyi gizle
    yeni_ornekler = lsb_gizle(ornekler, veri_binary)

    # 4. Yeni dosyayı kaydet
    wavfile.write(cikti_yolu, oran, yeni_ornekler.astype(np.int16))
    print(f"Gizleme basarili: {cikti_yolu}")

# Örnek kullanım
if __name__ == "__main__":
    gizle("test.wav", "output_stego.wav", "gizli_veri.txt")
