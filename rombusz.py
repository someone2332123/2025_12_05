def sor(leptek, szel_jel, kozep_jel):
    szo = ""
    szo += szel_jel
    for i in range(leptek):
        szo += kozep_jel
    szo += szel_jel
    return szo 

def fele(kezdo, veg, leptek):
    for i in range(kezdo, veg + 1, leptek):
        print(f"\033[92m{sor(i, '.', 'fa'):^120}")

def alja(kezdo, veg, leptek):
    for i in range(kezdo +2, veg - 2, leptek):
        print(f"\033[0;33m{sor(i, '|', '|'):^120}")

def teljes(leptek):
    fele(0, leptek, 1)
    alja(0, leptek, 2)



