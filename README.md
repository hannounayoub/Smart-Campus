# Smart Campus : réseau de télécommunications d'un campus multi-sites

Projet APP Télécoms du cycle ingénieur de l'ISEP Paris (septembre et octobre 2026, 26 h), réalisé en équipe de 6.

## Le besoin

Une université répartie sur plusieurs sites veut surveiller la qualité de l'environnement dans ses bâtiments : CO₂, température, humidité et niveau sonore. Il faut concevoir le réseau qui achemine les mesures des capteurs jusqu'à une plateforme web centrale, de façon fiable et avec une faible consommation d'énergie.

## L'architecture retenue

Aucune technologie ne couvre à la fois toutes les distances et tous les débits. Le réseau a donc trois niveaux, chacun avec la technologie adaptée à sa portée et à son débit :

| Liaison | Technologie | Ordre de grandeur |
| --- | --- | --- |
| Capteurs vers passerelles | Bluetooth | 3 m, 100 kbit/s par capteur |
| Passerelles vers serveur | Wi-Fi | 250 Mbit/s |
| Administrateur mobile vers serveur | 4G (LTE) | plusieurs kilomètres, sans infrastructure à installer |
| Entre les sites | Liaison filaire | 1 Gbit/s sur 50 km |

Chaque liaison a été étudiée par un bilan de liaison (affaiblissement, PIRE, rapport signal sur bruit avec la capacité de Shannon), complété par des mesures de terrain : transferts Bluetooth, RSSI Wi-Fi, relevés radio 4G sur smartphone, repérage des stations de base avec Cartoradio.

## Ma partie : la liaison entre les sites

Objectif : tenir 1 Gbit/s sur 50 km. Pour chaque support (3 types de fibre optique et le câble coaxial), j'ai calculé :

1. Le SNR nécessaire, avec la formule de Shannon : SNR = 2^(C/B) − 1, avec C = 1 Gbit/s et B la bande passante du support.
2. Le signal minimal à recevoir (RSSI) : bruit thermique = −174 + 10·log10(B) en dBm, puis RSSI minimal = SNR (dB) + bruit (dBm).
3. La portée maximale : (puissance émise − RSSI minimal) divisée par l'affaiblissement du câble en dB/km.

Exemple, la fibre monomode : il faut un SNR de 21,5 dB et un bruit de −92,5 dBm, donc recevoir au moins −71 dBm. En émettant à +3,5 dBm, on peut perdre 74,5 dB. À 0,3 dB/km, la portée atteint 248,3 km, largement au-dessus des 50 km demandés.

Ces résultats ont servi à l'équipe pour compter les répéteurs nécessaires sur 50 km et choisir le meilleur support.

Le détail des calculs pour les quatre supports est dans [CALCULS.md](CALCULS.md), et le script Python qui les refait est [liaison_inter_sites.py](liaison_inter_sites.py).

## Compétences mobilisées

Bilan de liaison, capacité de Shannon, rapport signal sur bruit, bruit thermique, RSSI, propagation radio, fibres optiques, réseaux cellulaires 4G, Bluetooth, Wi-Fi, travail en équipe et présentation orale.

## Auteur de cette page

Ayoub Hannoun, élève ingénieur à l'ISEP Paris, groupe G1B.
