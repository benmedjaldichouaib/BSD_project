import string
ALPHA = string.ascii_uppercase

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
    print("Tous les tests passent ✅")