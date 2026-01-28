import pygame
import random
import sys

# Initialisation de pygame
pygame.init()

# Dimensions de la fenêtre
LARGEUR, HAUTEUR = 800, 600
screen = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("Jeu du Pendu - Pygame")

# Couleurs
BLANC = (236, 240, 241)
NOIR = (0, 0, 0)
BLEU = (52, 152, 219)
ROUGE = (231, 76, 60)
VERT = (46, 204, 113)
ORANGE = (243, 156, 18)
FOND = (44, 62, 80)

# Polices
FONT_TITRE = pygame.font.SysFont("arial", 40, bold=True)
FONT_MOT = pygame.font.SysFont("arial", 36, bold=True)
FONT_TEXTE = pygame.font.SysFont("arial", 22)

# Liste de mots
MOTS = [
    "python", "ordinateur", "programmation", "internet", "clavier",
    "souris", "ecran", "logiciel", "fichier", "reseau",
    "serveur", "windows", "linux", "android", "application",
    "developpeur", "algorithme", "variable", "fonction", "classe"
]

MAX_ERREURS = 7

class JeuDuPendu:
    def __init__(self):
        self.score = 0
        self.nouvelle_partie()

    def nouvelle_partie(self):
        self.mot_secret = random.choice(MOTS)
        self.lettres_trouvees = []
        self.lettres_essayees = []
        self.erreurs = 0

    def afficher_mot(self):
        return " ".join(
            lettre if lettre in self.lettres_trouvees else "_"
            for lettre in self.mot_secret
        )

    def verifier_lettre(self, lettre):
        if lettre in self.lettres_essayees:
            return

        self.lettres_essayees.append(lettre)

        if lettre in self.mot_secret:
            self.lettres_trouvees.append(lettre)
            if all(l in self.lettres_trouvees for l in self.mot_secret):
                self.score += 10
                self.nouvelle_partie()
        else:
            self.erreurs += 1
            if self.erreurs >= MAX_ERREURS:
                if self.score > 0:
                    self.score -= 5
                self.nouvelle_partie()

def dessiner_pendu(erreurs):
    x, y = 150, 400

    if erreurs >= 1:
        pygame.draw.line(screen, BLANC, (x, y), (x + 100, y), 3)
    if erreurs >= 2:
        pygame.draw.line(screen, BLANC, (x + 50, y), (x + 50, y - 200), 3)
    if erreurs >= 3:
        pygame.draw.line(screen, BLANC, (x + 50, y - 200), (x + 150, y - 200), 3)
    if erreurs >= 4:
        pygame.draw.circle(screen, ROUGE, (x + 150, y - 170), 20, 3)
    if erreurs >= 5:
        pygame.draw.line(screen, ROUGE, (x + 150, y - 150), (x + 150, y - 90), 3)
    if erreurs >= 6:
        pygame.draw.line(screen, ROUGE, (x + 150, y - 130), (x + 120, y - 100), 3)
        pygame.draw.line(screen, ROUGE, (x + 150, y - 130), (x + 180, y - 100), 3)
    if erreurs >= 7:
        pygame.draw.line(screen, ROUGE, (x + 150, y - 90), (x + 120, y - 60), 3)
        pygame.draw.line(screen, ROUGE, (x + 150, y - 90), (x + 180, y - 60), 3)

# Jeu
jeu = JeuDuPendu()
clock = pygame.time.Clock()

# Boucle principale
while True:
    clock.tick(60)
    screen.fill(FOND)

    # Gestion des événements
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.unicode.isalpha():
                jeu.verifier_lettre(event.unicode.lower())

    # Titre
    titre = FONT_TITRE.render("JEU DU PENDU", True, BLANC)
    screen.blit(titre, (LARGEUR // 2 - titre.get_width() // 2, 20))

    # Score
    score_txt = FONT_TEXTE.render(f"Score : {jeu.score}", True, ORANGE)
    screen.blit(score_txt, (20, 20))

    # Mot
    mot_txt = FONT_MOT.render(jeu.afficher_mot(), True, BLEU)
    screen.blit(mot_txt, (LARGEUR // 2 - mot_txt.get_width() // 2, 150))

    # Lettres essayées
    lettres_txt = FONT_TEXTE.render(
        "Lettres essayées : " + ", ".join(jeu.lettres_essayees),
        True,
        BLANC
    )
    screen.blit(lettres_txt, (20, 500))

    # Dessin du pendu
    dessiner_pendu(jeu.erreurs)

    pygame.display.flip()
