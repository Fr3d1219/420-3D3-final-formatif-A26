# ============================================================
# app.py — Frontend Flask — CORRIGÉ FORMATIF
# SoundBox — visualisation de la bibliothèque musicale
# ============================================================
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask, render_template
from musique import Chanson, Album, Playlist, creer_composant

app = Flask(__name__)

# ── Données ────────────────────────────────────────────────
# Tous les objets sont créés via la fabrique creer_composant().

s1 = creer_composant("chanson", {"nom": "Bohemian Rhapsody", "artiste": "Queen",           "duree": 354.0})
s2 = creer_composant("chanson", {"nom": "We Will Rock You",  "artiste": "Queen",           "duree": 122.0})
s3 = creer_composant("chanson", {"nom": "Thriller",          "artiste": "Michael Jackson", "duree": 358.0})
s4 = creer_composant("chanson", {"nom": "Billie Jean",       "artiste": "Michael Jackson", "duree": 294.0})
s5 = creer_composant("chanson", {"nom": "Hotel California",  "artiste": "Eagles",          "duree": 391.0})
s6 = creer_composant("chanson", {"nom": "Go Your Own Way",   "artiste": "Fleetwood Mac",   "duree": 215.0})
s7 = creer_composant("chanson", {"nom": "Dreams",            "artiste": "Fleetwood Mac",   "duree": 254.0})

album_queen   = creer_composant("album", {"nom": "Greatest Hits", "artiste": "Queen"})
album_jackson = creer_composant("album", {"nom": "Thriller",      "artiste": "Michael Jackson"})
album_fleet   = creer_composant("album", {"nom": "Rumours",       "artiste": "Fleetwood Mac"})

album_queen.ajouter(s1)
album_queen.ajouter(s2)
album_jackson.ajouter(s3)
album_jackson.ajouter(s4)
album_fleet.ajouter(s6)
album_fleet.ajouter(s7)

playlist_soiree = creer_composant("playlist", {"nom": "Soirée Classic Rock"})
playlist_soiree.ajouter(album_queen)
playlist_soiree.ajouter(album_jackson)
playlist_soiree.ajouter(s5)

playlist_route = creer_composant("playlist", {"nom": "Road Trip"})
playlist_route.ajouter(album_fleet)
playlist_route.ajouter(playlist_soiree)   # playlist imbriquée !

bibliotheque = creer_composant("playlist", {"nom": "Ma bibliothèque"})
bibliotheque.ajouter(playlist_route)


# ── Helpers ────────────────────────────────────────────────

def _vers_dict(composant, niveau=0):
    icones = {Chanson: "🎵", Album: "💿", Playlist: "📋"}
    icone  = icones.get(type(composant), "•")
    nom    = getattr(composant, "nom", None) or getattr(composant, "titre", str(composant))
    mins, secs = divmod(int(composant.duree_totale()), 60)
    node = {
        "nom":     nom,
        "icone":   icone,
        "niveau":  niveau,
        "duree":   f"{mins}:{secs:02d}",
        "pistes":  composant.nombre_pistes(),
        "enfants": [],
    }
    for e in getattr(composant, "_enfants", []):
        node["enfants"].append(_vers_dict(e, niveau + 1))
    return node


# ── Route ──────────────────────────────────────────────────

@app.route("/")
def index():
    arbre = _vers_dict(bibliotheque)
    return render_template("index.html", arbre=arbre,
                           duree_totale=bibliotheque.duree_totale(),
                           nb_pistes=bibliotheque.nombre_pistes())


if __name__ == "__main__":
    app.run(debug=True)