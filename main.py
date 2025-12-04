"""
Programme principal pour la manipulation de listes de nombres entiers
lues depuis un fichier CSV.
    """
#### Imports et définition des variables globales

FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    l = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            numbers= line.split(";")
            numbers = [int(n) for n in numbers]
            l.append(numbers)
    return l

def get_list_k(data, k):
    """Retourne la k-ième liste de données

    Args:
        data (list): liste de listes d'entiers
        k (int): indice de la liste à récupérer

    Returns:
        list: la k-ième liste
    """
    return data[k]

def get_first(l):
    """Retourne le premier élément de la liste

    Args:
        l (list): liste d'entiers

    Returns:
        int: le premier élément
    """
    return l[0]

def get_last(l):
    """Retourne le dernier élément de la liste

    Args:
        l (list): liste d'entiers

    Returns:
        int: le dernier élément
    """
    return l[-1]

def get_max(l):
    """Retourne le maximum de la liste

    Args:
        l (list): liste d'entiers

    Returns:
        int: le maximum de la liste
    """
    max_value = get_first(l)
    for n in l:
        max_value = max(max_value, n)
    return max_value

def get_min(l):
    """Retourne le minimum de la liste

    Args:
        l (list): liste d'entiers

    Returns:
        int: le minimum de la liste
    """
    min_value = get_first(l)
    for n in l:
        min_value = min(min_value, n)
    return min_value

def get_sum(l):
    """Retourne la somme des éléments de la liste

    Args:
        l (list): liste d'entiers

    Returns:
        int: la somme des éléments
    """
    total = 0
    for n in l:
        total += n
    return total


#### Fonction principale


def main():
    """Fonction principale pour tester les fonctions secondaires."""
    data = read_data(FILENAME)
    for i, l in enumerate(data):
        print(i, l)
    k = 37
    print(k, get_list_k(data, 37))


if __name__ == "__main__":
    main()
