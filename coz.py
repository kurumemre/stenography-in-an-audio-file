# coz.py

import numpy as np
from scipy.io import wavfile
from utils import binary_to_metin, dosya_yaz

def lsb_coz(ornekler):
    binary_veri = ""
    for i in range(len(ornekler)):
        lsb = str(ornekler[i] & 1)
        binary_veri += lsb
        # Bitiş desenini kontrol et
        if binary_veri.endswith("1111111111111110"):
            break
    return binary_veri[:-16]  # Bitiş işaretini çıkar

def coz(wav_yolu, cikti_yolu):
    # 1. Ses dosyasını oku
    oran, ornekler = wavfile.read(wav_yolu)

    # Stereo ise mono yap
    if len(ornekler.shape) > 1:
        ornekler = ornekler[:, 0]

    # 2. LSB'leri toplayarak veriyi elde et
    gizli_binary = lsb_coz(ornekler)

    # 3. Binary'den metne çevir
    gizli_metin = binary_to_metin(gizli_binary)

    # 4. Dosyaya yaz
    dosya_yaz(gizli_metin, cikti_yolu)
    print(f"Gizli veri cikarildi: {cikti_yolu}")

# Örnek kullanım
if __name__ == "__main__":
    coz("output_stego.wav", "cozulmus_veri.txt")
