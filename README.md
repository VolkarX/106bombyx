# 106bombyx

⚠️ **Avertissement : Ce projet est un projet réalisé dans le cadre du cursus Epitech. Toute réutilisation, copie ou plagiat de ce code à des fins d'évaluation est strictement interdite et vous expose à des sanctions (tricherie/plagiat avec la moulinette/norminette).**

## Description

Le projet **106bombyx** est un programme mathématique modélisant le taux de croissance d'une population de papillons (les fameux *bombyx*). Il utilise une suite logistique pour simuler l'évolution de la population au fil de différentes générations. L'équation utilisée est la suivante : 
`x_{i+1} = k * x_i * ((1000 - x_i) / 1000)`

## Prérequis

- **Python 3**
- Utilitaire **Make**

## Compilation (Installation)

Pour configurer le programme exécutable, utilisez `make` via le fichier `Makefile` inclus :

```bash
make
```

Cela créera un fichier exécutable `106bombyx` à partir de `main.py`.

## Utilisation

Le programme s'utilise de deux manières en ligne de commande :

```bash
./106bombyx n [k | i0 i1]
```

### Arguments

* `n` : nombre d'individus de la première génération (génération initiale).
* `k` : taux de croissance, de 1 à 4 (inclus). Affiche la population pour les 100 premières générations.
* `i0` : génération de départ pour l'affichage (incluse).
* `i1` : génération de fin pour l'affichage (incluse). 
> *Note : lorsqu'on spécifie `i0` et `i1`, le programme fait varier le taux de croissance `k` de 1.00 à 4.00 et affiche la population correspondante de la génération `i0` à `i1`.*

### Exemples

1. **Afficher l'évolution sur 100 générations avec une population initiale de 10 et un taux de 3.3 :**
```bash
./106bombyx 10 3.3
```

2. **Afficher les populations pour des taux allant de 1.00 à 4.00, à partir de la génération 100 jusqu'à la 120, avec une population initiale de 10 :**
```bash
./106bombyx 10 100 120
```

### Help

Pour afficher l'aide du programme :
```bash
./106bombyx -h
```
