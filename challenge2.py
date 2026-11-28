"""TP2 - Challenge : resolution des 3 questions avec CryptoBox (Vigenere)."""
from cryptobox import vigenere_dechiffrer, casseur_vigenere

# ---------- Question 1 : flag Vigenere (cle donnee) ----------
message = "AMJATAXM"
cle1 = "VROVZX"
flag1 = vigenere_dechiffrer(message, cle1)
print("Challenge 1 - flag Vigenere :", flag1)

# ---------- Question 2 : casseur (longueur de cle connue = 6) ----------
with open("casseur.txt", encoding="utf-8") as f:
    texte2 = f.read()

cle2 = casseur_vigenere(texte2, 6)
print("\nChallenge 2 - cle trouvee :", cle2)
print("Verification (debut du texte dechiffre) :")
print(vigenere_dechiffrer(texte2, cle2)[:200])

# ---------- Bonus : longueur inconnue (essai de L = 2 a 10) ----------
with open("bonus.txt", encoding="utf-8") as f:
    texte3 = f.read()

print("\nBonus - essais pour chaque longueur L :")
for L in range(2, 11):
    cle = casseur_vigenere(texte3, L)
    apercu = vigenere_dechiffrer(texte3, cle)[:60].replace("\n", " ")
    print(f"L={L:2d} cle={cle:<10} -> {apercu}")
print("\nLa bonne longueur est la plus petite qui donne un texte lisible.")
