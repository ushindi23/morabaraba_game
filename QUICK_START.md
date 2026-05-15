# Morabaraba - Guide de Démarrage Rapide

Démarrez votre jeu en 3 minutes ! 🚀

## 1. Installation Rapide (2 minutes)

### Windows
```bash
# Ouvrir PowerShell ou CMD dans le dossier du jeu
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Mac / Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 2. Lancer le Jeu (30 secondes)

```bash
python main.py
```

Une fenêtre s'affichera avec le menu de sélection du mode.

## 3. Jouer

### Menu Principal
1. **Joueur vs Joueur** : Deux joueurs sur le même appareil
2. **Joueur vs IA** : Choisissez la difficulté (Facile/Moyen/Difficile)

### Pendant le Jeu
- **Phase Placement** : Cliquez sur des positions vides pour placer vos pions
- **Phase Mouvement** : 
  1. Cliquez sur votre pion (il devient jaune)
  2. Cliquez sur une position verte (case valide)
  3. Votre pion se déplace
- **Gagnez** : Alignez 3 pions !

## Cheat Sheet

| Action | Résultat |
|--------|----------|
| Cliquer position vide (Placement) | Placer un pion |
| Cliquer mon pion (Mouvement) | Sélectionner |
| Cliquer position verte | Déplacer le pion |
| Cliquer pion sélectionné | Désélectionner |
| Bouton "Rejouer" | Nouvelle partie |
| Bouton "Menu" | Retour menu principal |

## FAQ Express

**Q: Le jeu est trop facile**
> Sélectionnez difficulté "Difficile" dans le menu

**Q: Comment ignorer un pion sélectionné ?**
> Cliquez dessus une deuxième fois

**Q: Y a-t-il un temps limite pour jouer ?**
> Non, prenez votre temps

**Q: Puis-je jouer sur mon téléphone ?**
> Oui ! Consultez la section "Compiler pour Android" du README

## Prochaines Étapes

- 📖 Lire la **règles du jeu** complètes dans README.md
- 🤖 Découvrir **comment fonctionne l'IA**
- 📱 **Compiler en APK** pour Android
- 🎨 **Personnaliser les couleurs** du jeu

## Besoin d'aide ?

1. Vérifiez que Python 3.8+ est installé : `python --version`
2. Assurez-vous d'être dans l'environnement virtuel (activé)
3. Relancez `pip install -r requirements.txt`
4. Consultez README.md pour le dépannage complet

---

**Prêt à jouer ?** Lancez `python main.py` 🎮
