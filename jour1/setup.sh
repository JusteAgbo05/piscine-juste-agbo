#!/bin/bash
# Exercice 2 : Script d'automatisation setup.sh

echo "Debut de l'exécution du script"

# Vérifier l'existence du fichier ama_piscine
if [ -d "ama_piscine" ]; then
echo "[AVERTISSEMENT] Le dossier 'ama_piscine' existe déjà. Continuer sans écraser."
else
echo "Création de dossiers..."
mkdir ama_piscine
fi

# S'assurer d'être dans le bon repertoire
cd ama_piscine || exit

# Création des sous-dossiers 
mkdir -p jour1 jour2 jour3

# Initiation des fichiers 

echo "Ecriture dans notes.txt"
touch jour1/script.sh jour1/donnees.csv jour1/rapport.md

echo "AMA - Piscine Cohorte - Jour 1" > jour1/notes.txt
echo "Etudiant : Juste" >> jour1/notes.txt
echo "Date : $(date +%d/%m/%Y)" >> jour1/notes.txt
echo "Statut : En cours" >> jour1/notes.txt

# Partie C : Opérations sur les fichiers 

echo "Manipulation des fichiers"
cp jour1/notes.txt jour2/
cp jour1/notes.txt jour3/

mv jour1/donnees.csv jour1/resultats_jour1.csv
mv jour1/rapport.md jour2/

# Note : suppression du script.sh de jour1 s'il y était.
if [ -f "jour1/script.sh" ]; then
    rm jour1/script.sh
fi

# Vérification de l'installation de Python

echo "Vérification du système Python..."
if command -v python3 &> /dev/null; then
    python_version=$(python3 --version)
    echo "[OK] Python est installé : $python_version"
else
    echo "Python n'est pas installé sur cette machin. Arrêt du script."
    exit 1
fi

# Generation du fichier des librairies python

pip list --format=freeze > jour1/librairies.txt 

# Vérification des librairies numpy, scipy et sympy

for lib in numpy scipy sympy; do
    if python3 -c "import $lib" &> /dev/null; then
        echo "Vérification de $lib : [OK]"
    else
        echo "Vérification de $lib : [MANQUANTE]"
    fi
done


# Récapitulatif complet de fin de script
echo ""
echo "RÉCAPITULATIF COMPLET "
echo "1. Arborescence générée :"
ls -R

echo ""
echo "2. Contenu final de jour1/notes.txt :"
cat jour1/notes.txt

echo ""
echo "3. Liste des librairies Python système enregistrée dans jour1/librairies.txt"
echo "Fin du script setup.sh exécuté avec succès"


# Revise le Jour 3.
