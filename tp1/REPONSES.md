# tp 1 · réponses

binôme :

## question 1

dans `config`, on règle ce qui concerne tout le site, comme la langue et le fuseau horaire. le catalogue et les fiches font partie de l'appli `reservations`.

## question 2

oui, la route existe toujours et la vue renvoie juste du texte. par contre, impossible d'afficher le catalogue car django ne cherche plus les fichiers html dans le dossier de l'appli.

## question 3

pas besoin de vérifier le résultat avant d'utiliser `materiel.nom`. si la référence n'existe pas, on peut gérer ce cas dans le `except`.

## question 4

il faut préciser `texte=` ou `categorie=`. du coup, `filtrer(texte="micro")` marche, mais `filtrer("micro")` donne une erreur.

## question 5

si on remplace `/materiels/` par `/fiches/` dans `urls.py`, on n'a rien à changer dans le html tant qu'on garde le même nom de route.

## question 6

sans la référence dans le chemin, on ne sait pas quelle fiche ouvrir. si on enlève `?q=thinkpad`, on a toujours le catalogue, juste sans le filtre.

## question 7

pour pouvoir la réutiliser sans django, par exemple dans un script python. c'est à la vue de transformer l'erreur en 404.

## question 8

- à cause des minuscules, la référence ne passe pas le convertisseur. django ne trouve aucune route et renvoie une 404.
- la deuxième passe, mais le matériel n'existe pas. cette fois, c'est la vue `fiche` qui déclenche la 404.

## question 9

on tombe sur la nouvelle vue avec `page="etat"`. `etat` est un slug valide et django s'arrête à la première route qui correspond.

## question 10

sur mobile, l'appli attend du json. elle peut lire directement le message dans `erreur` au lieu de devoir le chercher dans une page html.
