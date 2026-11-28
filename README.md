# CryptoBox

Outil de chiffrement et de cassage de codes classiques, écrit en Python **sans aucune bibliothèque de cryptographie**. Il est complété à chaque séance de TP.

- **Brique 1 (TP1)** : César, substitution, transposition par colonnes
- **Brique 2 (TP2)** : chiffrement Vigenère et casseur automatique de Vigenère

## Contenu du dépôt

| Fichier | Rôle |
|---|---|
| `cryptobox.py` | L'outil : toutes les fonctions de chiffrement, déchiffrement et cassage, plus les tests |
| `challenge.py` | Script qui résout questions du challenge TP1 avec l'outil |
| `challenge2.py` | Script qui résout les trois questions du challenge TP2 avec l'outil |
| `casseur.txt` | Texte chiffré du challenge « casseur » (longueur de clé connue) |
| `bonus.txt` | Texte chiffré du bonus (longueur de clé inconnue) |

## Lancer l'outil

Python 3 est nécessaire. Aucune installation de module : seuls `string` et `unicodedata`, deux modules standard du langage, sont importés (ils ne font pas de cryptographie).

```bash
# Lancer les tests (exemples des sujets)
python cryptobox.py

# Résoudre le challenge TP2
python challenge2.py
```

Si tout va bien, `python cryptobox.py` affiche : `Tous les tests passent ✅`.

Utilisation dans un autre script :

```python
from cryptobox import *

vigenere_chiffrer("ATTAQUE A L'AUBE", "CLE")   # "CEXCBYG L P'CFFG"
cesar_brute_force("ERQMRXU")                    # affiche les 25 clés possibles
casseur_vigenere(texte, 6)                      # retrouve une clé de 6 lettres
```

## Fonctions disponibles

| Chiffrement | Fonctions |
|---|---|
| César | `cesar_chiffrer(msg, k)`, `cesar_dechiffrer(msg, k)`, `cesar_brute_force(msg)` |
| Substitution | `subst_chiffrer(msg, cle)`, `subst_dechiffrer(msg, cle)` |
| Transposition | `transpo_chiffrer(msg, mot)`, `transpo_dechiffrer(msg, mot)` |
| Vigenère | `vigenere_chiffrer(texte, cle)`, `vigenere_dechiffrer(texte, cle)` |
| Casseur Vigenère | `casseur_vigenere(texte, L)` |

## Comment fonctionnent les algorithmes

### César
Chaque lettre est décalée de `k` positions : `C = (M + k) mod 26`, avec A = 0, B = 1, ..., Z = 25. Le code utilise `ord(c) - 65` pour obtenir le numéro de la lettre. Le déchiffrement est un chiffrement avec `-k`. La **force brute** affiche le déchiffrement pour les 25 clés possibles, et on repère à l'œil le texte lisible.

### Substitution
La clé est un alphabet de 26 lettres : A est remplacé par la 1re lettre de la clé, B par la 2e, etc. Pour chiffrer, on prend `cle[numéro de la lettre]`. Pour déchiffrer, on cherche la lettre dans la clé avec `cle.index(c)` : sa position donne la lettre d'origine.

### Transposition par colonnes
1. Le message est écrit en lignes sous le mot-clé, la dernière ligne étant complétée par des `X`.
2. Les colonnes sont numérotées dans l'ordre alphabétique des lettres du mot-clé (à égalité, de gauche à droite).
3. On lit chaque colonne de haut en bas, dans cet ordre.

Pour déchiffrer, on calcule le nombre de lignes (`longueur du message / longueur du mot-clé`), on découpe le message en colonnes de cette hauteur, on remet chaque colonne à sa place d'origine, puis on lit ligne par ligne.

### Vigenère
C'est un César dont le décalage change à chaque lettre, selon une clé qui se répète : `C = (M + clé[i]) mod 26`.

Conventions respectées :
- Le texte est mis en majuscules et les accents sont retirés (`normaliser`).
- Les espaces, chiffres et ponctuation sont recopiés tels quels.
- La clé n'avance que sur les lettres : un espace, une virgule ou un chiffre ne consomme pas de lettre de clé.

Le déchiffrement utilise le même code avec le décalage soustrait.

### Casseur de Vigenère
Entrées : un texte chiffré en français (assez long) et la longueur `L` de la clé.

1. On ne garde que les lettres du texte.
2. On découpe en `L` colonnes : lettres 1, 1+L, 1+2L... pour la colonne 1, etc. (`lettres[j::L]`). Chaque colonne est chiffrée avec une seule lettre de clé, donc c'est un simple César.
3. Dans chaque colonne, on compte les lettres et on prend la plus fréquente. En français, la lettre la plus fréquente est **E**, donc c'est un E chiffré.
4. Décalage = (lettre trouvée − E) mod 26. La lettre de clé est la lettre de ce rang (A = 0, B = 1...).
5. On assemble les `L` lettres : c'est la clé.

On vérifie ensuite en déchiffrant avec `vigenere_dechiffrer` : le texte doit être lisible.

**Cas où la longueur est inconnue** : on essaie `L = 2` à `10` et on garde la plus petite longueur qui donne un texte lisible (voir `challenge2.py`). Les multiples de la vraie longueur donnent aussi une clé qui marche, d'où le choix de la plus petite.

**Limite** : la méthode suppose que E est la lettre la plus fréquente. Sur un texte trop court, la statistique est mauvaise et la clé peut être fausse.

## Tests

`python cryptobox.py` vérifie les exemples des sujets, dans les deux sens :

- César, `k = 3` : `BONJOUR` ↔ `ERQMRXU`
- Substitution, clé `QWERTYUIOPASDFGHJKLZXCVBNM` : `ATTAQUE` ↔ `QZZQJXT`
- Transposition, mot-clé `PORTE` : `RENDEZVOUSAMIDI` ↔ `ESIEVMRZANOIDUD`
- Vigenère, clé `CLE` : `ATTAQUE A L'AUBE` ↔ `CEXCBYG L P'CFFG`
- Vigenère, clé `TP` : `LA CLE, 14H` → `EP VAX, 14W`




## Auteurs

Binôme 08 : BENMEDJALDI_CHOUAIB DEKKAR_RIAD
