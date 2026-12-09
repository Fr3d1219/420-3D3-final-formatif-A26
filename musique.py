# ============================================================
# musique.py — CORRIGÉ FORMATIF
# Système de gestion de musique — SoundBox
# ============================================================
# Patrons : COMPOSITE + FABRIQUE
# ============================================================
from abc import ABC, abstractmethod


# ============================================================
# COMPOSITE — interface commune (Component)
# ============================================================

class ComposantAudio(ABC):
    """Interface commune à tous les éléments du système musical."""

    @abstractmethod
    def duree_totale(self) -> float:
        pass

    @abstractmethod
    def nombre_pistes(self) -> int:
        pass

    @abstractmethod
    def afficher(self, indent: int = 0) -> None:
        pass


# ============================================================
# COMPOSITE — feuille (Leaf)
# ============================================================

class Chanson(ComposantAudio):
    def __init__(self, titre: str, artiste: str, duree: float):
        self._titre   = titre
        self._artiste = artiste
        self._duree   = duree   # en secondes

    @property
    def titre(self) -> str:
        return self._titre

    @property
    def artiste(self) -> str:
        return self._artiste

    def duree_totale(self) -> float:
        return self._duree

    def nombre_pistes(self) -> int:
        return 1

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self._duree), 60)
        print(f"{prefix}🎵 {self._titre} — {self._artiste}  ({mins}:{secs:02d})")


# ============================================================
# COMPOSITE — classe de base des composites (Composite)
# ============================================================

class Composite(ComposantAudio):
    """Factorise _enfants, ajouter() et la délégation aux enfants."""

    def __init__(self):
        self._enfants: list[ComposantAudio] = []

    def ajouter(self, composant: ComposantAudio) -> None:
        self._enfants.append(composant)

    def duree_totale(self) -> float:
        return sum(e.duree_totale() for e in self._enfants)

    def nombre_pistes(self) -> int:
        return sum(e.nombre_pistes() for e in self._enfants)

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self.duree_totale()), 60)
        print(f"{prefix}📋 {self.__class__.__name__}  ({mins}:{secs:02d} / {self.nombre_pistes()} pistes)")
        for e in self._enfants:
            e.afficher(indent + 1)


# ============================================================
# COMPOSITE — composites concrets
# ============================================================

class Album(Composite):
    def __init__(self, titre: str, artiste: str):
        super().__init__()
        self._titre   = titre
        self._artiste = artiste

    @property
    def titre(self) -> str:
        return self._titre

    @property
    def artiste(self) -> str:
        return self._artiste

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self.duree_totale()), 60)
        print(f"{prefix}💿 Album : {self._titre} — {self._artiste}  ({mins}:{secs:02d} / {self.nombre_pistes()} pistes)")
        for e in self._enfants:
            e.afficher(indent + 1)


class Playlist(Composite):
    def __init__(self, nom: str):
        super().__init__()
        self._nom = nom

    @property
    def nom(self) -> str:
        return self._nom

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self.duree_totale()), 60)
        print(f"{prefix}📋 Playlist : {self._nom}  ({mins}:{secs:02d} / {self.nombre_pistes()} pistes)")
        for e in self._enfants:
            e.afficher(indent + 1)


# ============================================================
# FABRIQUE
# ============================================================

def creer_composant(type_composant: str, donnees: dict) -> ComposantAudio:
    """Crée et retourne le bon ComposantAudio selon le type demandé.

    Types acceptés et clés attendues dans `donnees` :
        "chanson"  → "nom", "artiste", "duree"
        "album"    → "nom", "artiste"
        "playlist" → "nom"
    Lève ValueError si le type est inconnu.
    """
    if type_composant == "chanson":
        return Chanson(donnees["nom"], donnees["artiste"], donnees["duree"])
    elif type_composant == "album":
        return Album(donnees["nom"], donnees["artiste"])
    elif type_composant == "playlist":
        return Playlist(donnees["nom"])
    raise ValueError(f"Type de composant inconnu : {type_composant!r}")


# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    s1 = creer_composant("chanson", {"nom": "Bohemian Rhapsody", "artiste": "Queen",   "duree": 354.0})
    s2 = creer_composant("chanson", {"nom": "We Will Rock You",  "artiste": "Queen",   "duree": 122.0})
    s3 = creer_composant("chanson", {"nom": "Thriller",          "artiste": "Jackson", "duree": 358.0})
    s4 = creer_composant("chanson", {"nom": "Billie Jean",       "artiste": "Jackson", "duree": 294.0})
    s5 = creer_composant("chanson", {"nom": "Hotel California",  "artiste": "Eagles",  "duree": 391.0})

    album_queen = creer_composant("album", {"nom": "Greatest Hits", "artiste": "Queen"})
    album_queen.ajouter(s1)
    album_queen.ajouter(s2)

    album_jackson = creer_composant("album", {"nom": "Thriller", "artiste": "Michael Jackson"})
    album_jackson.ajouter(s3)
    album_jackson.ajouter(s4)

    ma_playlist = creer_composant("playlist", {"nom": "Soirée Classic Rock"})
    ma_playlist.ajouter(album_queen)
    ma_playlist.ajouter(album_jackson)
    ma_playlist.ajouter(s5)

    # Playlist imbriquée (n'importe quelle profondeur)
    mega_playlist = creer_composant("playlist", {"nom": "Méga soirée"})
    mega_playlist.ajouter(ma_playlist)
    mega_playlist.ajouter(s5)

    mega_playlist.afficher()
    print()
    print(f"Durée totale : {mega_playlist.duree_totale():.0f} s")
    print(f"Nombre de pistes : {mega_playlist.nombre_pistes()}")