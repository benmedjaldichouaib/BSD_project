from cryptobox import *

c = "JEFWSXWXPXEX"
c = transpo_dechiffrer(c, "BALCON")                    # couche 3
c = subst_dechiffrer(c, "VWXCOPUSABQNGRJTYZEIMKHLDF")  # couche 2
cesar_brute_force(c)                                   # couche 1