# tp 2 · réponses

binôme :

## question 1

si je rajoute un champ sans lancer `makemigrations`, il n'y a pas de fichier pour ajouter la colonne. si j'oublie juste `migrate`, le fichier existe mais la colonne manque toujours dans la base.

## question 2

en supprimant la catégorie « ordinateurs », j'aurais aussi supprimé les trois ordinateurs du catalogue.

## question 3

juste `api_liste` et `api_detail` pour remplacer `asdict` par `en_dict()`. les autres vues appellent toujours les mêmes fonctions dans `catalogue.py`.

## question 4

10 au total. une pour récupérer les 9 matériels, puis une par matériel pour lire sa catégorie, même quand plusieurs ont la même.

## question 5

quand on parcourt le résultat, par exemple dans la boucle de `api_liste`. appeler `filtrer()` tout seul prépare la requête.

## question 6

depuis la console, je peux créer une réservation sans passer par la vue. avec la contrainte, la base refuse quand même une fin avant le début.

## question 7

ici on compare deux dates sur une seule ligne. pour savoir si la caméra est déjà prise, il faudrait aussi regarder les autres réservations de cette caméra.

## question 8

non, les étudiants passent par le site pour réserver. l'admin sert au personnel de l'école, par exemple pour mettre un ordinateur en maintenance.

## question 9

si la caméra est déjà prise, le site fait bien son travail en refusant la demande. une erreur, ce serait par exemple de ne plus pouvoir joindre la base.

## question 10

les deux peuvent voir la caméra libre avant que la première demande soit enregistrée. on risque de la réserver deux fois pour les mêmes dates.

## question 11

un mot de passe et un jeton de connexion.
