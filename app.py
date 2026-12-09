# ============================================================
# app.py — Frontend Flask — NE PAS MODIFIER
# SoundBox — visualisation de la bibliothèque musicale
# ============================================================
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from flask import Flask, render_template
from musique import Chanson, Album, ComposantAudio, Playlist

app = Flask(__name__)

def creer_composant(type_: str, donnees:dict) -> ComposantAudio:
    """Fabrique de composants audio (Chanson, Album, Playlist)."""
    classes = {
        "chanson": Chanson,
        "album":   Album,
        "playlist": Playlist,
    }
    cls = classes.get(type_.lower())
    if cls is None:
        raise ValueError(f"Type de composant inconnu : {type_}")
    if cls is Chanson:
        return cls(donnees["titre"], donnees["artiste"], donnees["duree"])
    elif cls is Album:
        album = cls(donnees["titre"], donnees["artiste"])
        for enfant in donnees.get("enfants", []):
            album.ajouter(creer_composant(enfant["type"], enfant))
        return album
    elif cls is Playlist:
        playlist = cls(donnees["nom"])
        for enfant in donnees.get("enfants", []):
            playlist.ajouter(creer_composant(enfant["type"], enfant))
        return playlist


# ── Données ────────────────────────────────────────────────
# NOTE : les objets sont créés directement ici, sans passer
# par une fabrique centralisée. C'est le problème que vous
# devez régler en créant creer_composant() dans musique.py.

s1 = creer_composant("chanson", {"titre": "Bohemian Rhapsody", "artiste": "Queen", "duree": 354.0})
s2 = creer_composant("chanson", {"titre": "We Will Rock You", "artiste": "Queen", "duree": 122.0})
s3 = creer_composant("chanson", {"titre": "Thriller", "artiste": "Michael Jackson", "duree": 358.0})
s4 = creer_composant("chanson", {"titre": "Billie Jean", "artiste": "Michael Jackson", "duree": 294.0})
s5 = creer_composant("chanson", {"titre": "Hotel California", "artiste": "Eagles", "duree": 391.0})
s6 = creer_composant("chanson", {"titre": "Go Your Own Way", "artiste": "Fleetwood Mac", "duree": 215.0})
s7 = creer_composant("chanson", {"titre": "Dreams", "artiste": "Fleetwood Mac", "duree": 254.0})

album_queen   = creer_composant("album", {"titre": "Greatest Hits", "artiste": "Queen"})
album_jackson = creer_composant("album", {"titre": "Thriller", "artiste": "Michael Jackson"})
album_fleet   = creer_composant("album", {"titre": "Rumours", "artiste": "Fleetwood Mac"})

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
    # NOTE : ce frontend s'attend à ce que les composites stockent leurs enfants
    # dans self._enfants (interface Composite). Tant que vous n'avez pas réusiné
    # Album et Playlist avec le patron Composite, les sous-éléments n'apparaîtront
    # pas dans l'arbre — c'est normal à ce stade.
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
