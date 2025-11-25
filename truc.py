def(fonction):
    x = int(input("Entrez un nombre : "))
    for i in range(0,9):    
        x += i
    return x

def tri_insertion(liste):
    for i in range(1, len(liste)):
        key = liste[i]
        j = i - 1
        while j >= 0 and key < liste[j]:
            liste[j + 1] = liste[j]
            j -= 1
        liste[j + 1] = key
    return liste