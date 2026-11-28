
import unicodedata

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def normaliser(texte):
    """Majuscules, accents retirés (é -> E)."""
    texte = unicodedata.normalize("NFD", texte.upper())
    return "".join(c for c in texte if unicodedata.category(c) != "Mn")

def _vigenere(texte, cle, sens):
    texte, cle = normaliser(texte), normaliser(cle)
    cle = "".join(c for c in cle if c in ALPHA)
    res, i = [], 0
    for c in texte:
        if c in ALPHA:                       # seules les lettres consomment la clé
            d = ALPHA.index(cle[i % len(cle)])
            res.append(ALPHA[(ALPHA.index(c) + sens * d) % 26])
            i += 1
        else:                                # espaces, chiffres, ponctuation : tels quels
            res.append(c)
    return "".join(res)

def vigenere_chiffrer(texte, cle):
    return _vigenere(texte, cle, +1)

def vigenere_dechiffrer(texte, cle):
    return _vigenere(texte, cle, -1)

def casseur_vigenere(texte, L):
    """Retrouve la clé de longueur L (lettre la plus fréquente de chaque colonne = E)."""
    lettres = [c for c in normaliser(texte) if c in ALPHA]
    cle = ""
    for j in range(L):
        colonne = lettres[j::L]
        freq = {c: colonne.count(c) for c in ALPHA}
        plus_frequente = max(ALPHA, key=lambda c: freq[c])
        decalage = (ALPHA.index(plus_frequente) - ALPHA.index("E")) % 26
        cle += ALPHA[decalage]
    return cle



# ---------- César ----------
def cesar_chiffrer(msg, k):
    return "".join(ALPHA[(ord(c) - 65 + k) % 26] for c in msg)

def cesar_dechiffrer(msg, k):
    return cesar_chiffrer(msg, -k)

def cesar_brute_force(msg):
    for k in range(1, 26):
        print(f"k={k:2d} : {cesar_dechiffrer(msg, k)}")

# ---------- Substitution ----------
def subst_chiffrer(msg, cle):
    return "".join(cle[ord(c) - 65] for c in msg)

def subst_dechiffrer(msg, cle):
    return "".join(ALPHA[cle.index(c)] for c in msg)

# ---------- Transposition par colonnes ----------
def _ordre_colonnes(mot):
    # indices des colonnes triés par lettre (égalité : de gauche à droite)
    return sorted(range(len(mot)), key=lambda i: (mot[i], i))

def transpo_chiffrer(msg, mot):
    n = len(mot)
    msg += "X" * (-len(msg) % n)              # complétion avec des X
    lignes = [msg[i:i + n] for i in range(0, len(msg), n)]
    return "".join("".join(l[col] for l in lignes) for col in _ordre_colonnes(mot))

def transpo_dechiffrer(msg, mot):
    n = len(mot)
    h = len(msg) // n                          # nombre de lignes
    colonnes = [None] * n
    for rang, col in enumerate(_ordre_colonnes(mot)):
        colonnes[col] = msg[rang * h:(rang + 1) * h]
    return "".join(colonnes[c][r] for r in range(h) for c in range(n))

# ---------- Tests ----------
if __name__ == "__main__":
    assert cesar_chiffrer("BONJOUR", 3) == "ERQMRXU"
    assert cesar_dechiffrer("ERQMRXU", 3) == "BONJOUR"
    cle = "QWERTYUIOPASDFGHJKLZXCVBNM"
    assert subst_chiffrer("ATTAQUE", cle) == "QZZQJXT"
    assert subst_dechiffrer("QZZQJXT", cle) == "ATTAQUE"
    assert transpo_chiffrer("RENDEZVOUSAMIDI", "PORTE") == "ESIEVMRZANOIDUD"
    assert transpo_dechiffrer("ESIEVMRZANOIDUD", "PORTE") == "RENDEZVOUSAMIDI"
    assert vigenere_chiffrer("ATTAQUE A L'AUBE", "CLE") == "CEXCBYG L P'CFFG"
    assert vigenere_chiffrer("LA CLE, 14H", "TP") == "EP VAX, 14W"
    assert vigenere_dechiffrer("CEXCBYG L P'CFFG", "CLE") == "ATTAQUE A L'AUBE"
    print("Tous les tests passent ✅")
