# utils.py

def metin_to_binary(metin):
    """Metni ikilik (binary) formata çevirir"""
    return ''.join(format(ord(karakter), '08b') for karakter in metin)

def binary_to_metin(binary):
    """İkilik (binary) veriyi tekrar metne çevirir"""
    metin = ''
    for i in range(0, len(binary), 8):
        byte = binary[i:i+8]
        if len(byte) < 8:
            continue
        metin += chr(int(byte, 2))
    return metin

def dosya_oku(dosya_yolu):
    """Dosya içeriğini metin olarak döndürür"""
    with open(dosya_yolu, 'r', encoding='utf-8') as f:
        return f.read()

def dosya_yaz(veri, dosya_yolu):
    """Veriyi dosyaya kaydeder"""
    with open(dosya_yolu, 'w', encoding='utf-8') as f:
        f.write(veri)
