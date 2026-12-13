import cv2  # Importe la bibliothèque OpenCV pour la vidéo et le traitement d'images
import numpy as np  # Importe NumPy pour calculer la médiane des tableaux de pixels


def classer_couleur(h, s, v):  # Définit la fonction qui identifie la couleur à partir de H, S et V
    if s < 60 and v > 150:  # Teste le blanc en premier : saturation faible et forte luminosité
        return "Blanc"  # Retourne "Blanc" si la condition est remplie
    if h < 8 or h > 170:  # Teste le rouge, qui se situe aux deux extrémités de l'échelle H (0 à 179)
        return "Rouge"  # Retourne "Rouge"
    elif 8 <= h < 22:  # Teste la plage de teinte correspondant à l'orange
        return "Orange"  # Retourne "Orange"
    elif 22 <= h < 38:  # Teste la plage de teinte correspondant au jaune
        return "Jaune"  # Retourne "Jaune"
    elif 38 <= h < 85:  # Teste la plage de teinte correspondant au vert
        return "Vert"  # Retourne "Vert"
    elif 85 <= h < 130:  # Teste la plage de teinte correspondant au bleu
        return "Bleu"  # Retourne "Bleu"
    else:  # Si les valeurs ne correspondent à aucune des 6 plages définies
        return f"Inconnu(H={int(h)},S={int(s)},V={int(v)})"  # Affiche les valeurs HSV pour aider à l'étalonnage


vid = cv2.VideoCapture(0)  # Ouvre le flux vidéo de la webcam principale (index 0)

if not vid.isOpened():  # Vérifie si la webcam s'est bien ouverte
    print("Webcam indisponible")  # Affiche un message d'erreur dans le terminal
    exit()  # Arrête immédiatement le programme

while True:  # Lance une boucle infinie pour lire le flux vidéo image par image
    ret, frame = vid.read()  # Capture une image de la webcam (ret = succès, frame = image BGR)
    if not ret:  # Vérifie si la capture de l'image a échoué
        print("Webcam indisponible")  # Affiche un message d'erreur
        break  # Sort de la boucle principale

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)  # Convertit l'image BGR en HSV avant de dessiner dessus

    hauteur, largeur, _ = frame.shape  # Récupère la hauteur et la largeur de l'image en pixels
    taille = 240  # Définit la taille (240x240 pixels) du grand carré de détection
    pas = taille // 3  # Calcule la taille d'une case de la grille 3x3 (80 pixels)
    x0 = (largeur - taille) // 2  # Calcule la coordonnée X du coin supérieur gauche pour centrer le carré
    y0 = (hauteur - taille) // 2  # Calcule la coordonnée Y du coin supérieur gauche pour centrer le carré
    x1 = x0 + taille  # Calcule la coordonnée X du coin inférieur droit du grand carré
    y1 = y0 + taille  # Calcule la coordonnée Y du coin inférieur droit du grand carré

    points = []  # Initialise la liste qui contiendra les coordonnées des 9 points centraux
    for ligne in range(3):  # Parcourt les 3 lignes de la grille (0, 1, 2)
        for col in range(3):  # Parcourt les 3 colonnes de la grille (0, 1, 2)
            px = x0 + col * pas + pas // 2  # Calcule la position X du centre de la facette courante
            py = y0 + ligne * pas + pas // 2  # Calcule la position Y du centre de la facette courante
            points.append((px, py))  # Ajoute le couple de coordonnées (px, py) à la liste

    cv2.rectangle(frame, (x0, y0), (x1, y1), (0, 255, 0), 2)  # Dessine le grand carré vert (épaisseur 2) sur l'image
    for (px, py) in points:  # Parcourt chacun des 9 points centraux
        cv2.rectangle(frame, (px - 5, py - 5), (px + 5, py + 5), (0, 255, 0), 2)  # Dessine un petit carré vert de 10x10 pixels

    cv2.imshow("Video du Rubik's cube", frame)  # Affiche l'image annotée dans une fenêtre nommée

    touche = cv2.waitKey(1) & 0xFF  # Attend 1 ms une touche clavier et récupère son code ASCII

    if touche == ord('d'):  # Vérifie si l'utilisateur a appuyé sur la touche 'd'
        couleurs = []  # Initialise la liste qui stockera les 9 couleurs détectées
        for (px, py) in points:  # Parcourt les 9 points centraux
            zone = hsv[py - 5:py + 5, px - 5:px + 5]  # Extrait le carré de 10x10 pixels autour du point (y avant x)
            h, s, v = np.median(zone, axis=(0, 1))  # Calcule la valeur médiane de H, S et V sur la zone
            couleurs.append(classer_couleur(h, s, v))  # Classe la couleur obtenue et l'ajoute à la liste

        print("\n--- Face détectée ---")  # Affiche un séparateur dans le terminal
        print(couleurs[0:3])  # Affiche les 3 couleurs de la première ligne
        print(couleurs[3:6])  # Affiche les 3 couleurs de la deuxième ligne
        print(couleurs[6:9])  # Affiche les 3 couleurs de la troisième ligne

    elif touche == ord('q'):  # Vérifie si l'utilisateur a appuyé sur la touche 'q'
        break  # Sort de la boucle pour fermer le programme

vid.release()  # Libère la webcam pour qu'elle puisse être réutilisée par d'autres programmes
cv2.destroyAllWindows()  # Ferme toutes les fenêtres ouvertes par OpenCV
    