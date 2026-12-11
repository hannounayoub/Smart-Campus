"""Liaison filaire entre deux sites du campus : 1 Gbit/s sur 50 km.

Pour chaque support, on calcule :
1. le SNR nécessaire avec Shannon : SNR = 2^(C/B) - 1 ;
2. le RSSI minimal : bruit thermique = -174 + 10 log10(B) dBm, puis RSSI min = SNR (dB) + bruit ;
3. la portée : (Pe - RSSI min) / affaiblissement en dB/km ;
4. le nombre de répéteurs sur 50 km : ceil(50 / portée) - 1.

Les caractéristiques des supports viennent du livret du projet Télécoms ISEP 2026/2027.
"""
import math

C = 1e9          # débit visé (bit/s)
DISTANCE = 50    # distance entre les sites (km)

# nom, bande passante (Hz), affaiblissement (dB/km), puissance émise (dBm)
SUPPORTS = [
    ("Fibre multimode à saut d'indice", 70e6, 2.0, -5.0),
    ("Fibre multimode à gradient d'indice", 100e6, 1.0, -6.5),
    ("Fibre monomode", 140e6, 0.3, 3.5),
    ("Câble coaxial", 500e6, 7.0, 10.0),
]

def bilan(B, att, pe):
    snr = 2 ** (C / B) - 1
    snr_db = 10 * math.log10(snr)
    bruit = -174 + 10 * math.log10(B)
    rssi_min = snr_db + bruit
    portee = (pe - rssi_min) / att
    repeteurs = max(0, math.ceil(DISTANCE / portee) - 1)
    return snr_db, bruit, rssi_min, portee, repeteurs

if __name__ == "__main__":
    print(f"{'Support':38} {'SNR (dB)':>9} {'Bruit (dBm)':>12} {'RSSI min (dBm)':>15} {'Portée (km)':>12} {'Répéteurs':>10}")
    for nom, B, att, pe in SUPPORTS:
        snr_db, bruit, rssi, portee, rep = bilan(B, att, pe)
        print(f"{nom:38} {snr_db:9.1f} {bruit:12.1f} {rssi:15.1f} {portee:12.1f} {rep:10d}")
