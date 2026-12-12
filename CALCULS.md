# Liaison entre les sites : le détail des calculs

Objectif : relier deux sites du campus distants de 50 km avec un débit de 1 Gbit/s. Je compare quatre supports filaires et je cherche lequel tient ce débit sur cette distance avec le moins de répéteurs.

## Les données de départ

Elles viennent du livret du projet Télécoms ISEP 2026/2027.

| Support | Bande passante B | Affaiblissement | Puissance émise Pe |
| --- | --- | --- | --- |
| Fibre multimode à saut d'indice | 70 MHz | 2 dB/km | -5 dBm |
| Fibre multimode à gradient d'indice | 100 MHz | 1 dB/km | -6,5 dBm |
| Fibre monomode | 140 MHz | 0,3 dB/km | +3,5 dBm |
| Câble coaxial | 500 MHz | 7 dB/km | +10 dBm |

## La méthode

1. SNR nécessaire, avec la capacité de Shannon C = B·log2(1 + SNR), donc SNR = 2^(C/B) − 1, avec C = 1 Gbit/s.
2. Bruit thermique sur la bande B : N = −174 + 10·log10(B) en dBm.
3. Signal minimal à recevoir : RSSI min = SNR (dB) + N (dBm).
4. Perte admissible : Pe − RSSI min, en dB.
5. Portée maximale : perte admissible divisée par l'affaiblissement en dB/km.
6. Répéteurs sur 50 km : arrondi supérieur de 50 / portée, moins 1.

## L'exemple détaillé : la fibre monomode

- C/B = 10⁹ / (140·10⁶) = 7,14, donc SNR = 2^7,14 − 1 ≈ 141, soit 21,5 dB.
- N = −174 + 10·log10(140·10⁶) = −174 + 81,5 = −92,5 dBm.
- RSSI min = 21,5 − 92,5 = −71 dBm.
- Perte admissible = 3,5 − (−71) = 74,5 dB.
- Portée = 74,5 / 0,3 = 248,3 km. Sur 50 km, aucun répéteur n'est nécessaire.

## Les résultats pour les quatre supports

Ce tableau est produit par le script [liaison_inter_sites.py](liaison_inter_sites.py), sans arrondi intermédiaire. C'est pour ça que la monomode donne 248,6 km au lieu de 248,3 km quand on arrondit le RSSI à −71 dBm.

| Support | SNR (dB) | Bruit (dBm) | RSSI min (dBm) | Portée (km) | Répéteurs sur 50 km |
| --- | --- | --- | --- | --- | --- |
| Fibre multimode à saut d'indice | 43,0 | −95,5 | −52,5 | 23,8 | 2 |
| Fibre multimode à gradient d'indice | 30,1 | −94,0 | −63,9 | 57,4 | 0 |
| Fibre monomode | 21,5 | −92,5 | −71,1 | 248,6 | 0 |
| Câble coaxial | 4,8 | −87,0 | −82,2 | 13,2 | 3 |

## Ce qu'on en retient

Le coaxial a la plus grande bande passante, donc il demande le SNR le plus faible. Mais avec 7 dB/km, son signal s'épuise en 13 km et il faudrait 3 répéteurs. La multimode à gradient d'indice passe juste les 50 km, sans marge. La monomode tient près de cinq fois la distance demandée grâce à son affaiblissement de 0,3 dB/km : c'est le support retenu par l'équipe pour relier les sites.

Ce calcul suppose un câble idéal. Il ne compte pas les pertes aux connecteurs et aux soudures, ni de marge de sécurité. Sur un vrai chantier, il faudrait les ajouter au bilan.

## Relancer le calcul

```
python liaison_inter_sites.py
```

Le script n'utilise que la bibliothèque standard de Python.

# Bilan de liaison Wi-Fi : le détail des calculs

Calcul fait en binôme, à partir des données du devoir : fréquence de 2,4 GHz, canal de 20 MHz, émission à 25 dBm, utilisateur à 10 m, interférences reçues de −85 dBm.

1. Puissance émise : 25 dBm = 10^(25/10) ≈ 316 mW.
2. Affaiblissement : A = 20·log10(2400) + 33·log10(10) − 5 = 67,6 + 33 − 5 = 95,6 dB.
3. Signal reçu : 25 − 95,6 = −70,6 dBm.
4. Bruit thermique : N = −174 + 10·log10(20·10⁶) ≈ −101 dBm.
5. SINR = signal / (interférences + bruit), en mW : 8,71·10⁻⁸ / (3,16·10⁻⁹ + 7,94·10⁻¹¹) ≈ 26,9, soit 14,3 dB.
6. Débit théorique (Shannon) : C = 20·10⁶ · log2(1 + 26,9) ≈ 96 Mbit/s.

Ici, ce sont les interférences qui limitent le débit : elles sont 16 dB au-dessus du bruit thermique. C'est un débit maximal théorique, une vraie liaison Wi-Fi donne moins.
