# ============================================================
# musique.py
# Système de gestion de musique — SoundBox
# ============================================================
# Ce code a été écrit rapidement. Il fonctionne, mais il est
# difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================

from patron_composite.composant_audio import ComposantAudio
from patron_composite.composite import Composite

# ============================================================
# Chanson
# ============================================================
'''
class Chanson:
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

    @property
    def duree(self) -> float:
        return self._duree

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self._duree), 60)
        print(f"{prefix}🎵 {self._titre} — {self._artiste}  ({mins}:{secs:02d})")
'''
class Chanson(ComposantAudio):
    def __init__(self, titre: str, artiste: str, duree: float):
        self._titre = titre
        self._artiste = artiste
        self._duree = duree

    
    @property
    def titre(self) -> str:
        return self._titre

    @property
    def artiste(self) -> str:
        return self._artiste

    @property
    def duree(self) -> float:
        return self._duree

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self._duree), 60)
        print(f"{prefix}🎵 {self._titre} — {self._artiste}  ({mins}:{secs:02d})")

# ============================================================
# Album
# ============================================================
'''
class Album:
    def __init__(self, titre: str, artiste: str):
        self._titre    = titre
        self._artiste  = artiste
        self._chansons = []   # contient uniquement des Chanson

    @property
    def titre(self) -> str:
        return self._titre

    def ajouter(self, chanson: Chanson) -> None:
        self._chansons.append(chanson)

    def duree_totale(self) -> float:
        total = 0.0
        for c in self._chansons:
            total += c._duree   # accès direct à l'attribut privé — pas idéal
        return total

    def nombre_pistes(self) -> int:
        return len(self._chansons)   # suppose que chaque élément est une Chanson

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self.duree_totale()), 60)
        print(f"{prefix}💿 {self._titre} — {self._artiste}  ({mins}:{secs:02d} / {self.nombre_pistes()} pistes)")
        for c in self._chansons:
            c.afficher(indent + 1)
'''
class Album(Composite):
    def __init__(self, titre: str, artiste: str):
        self._titre = titre
        self._artiste = artiste
        self._chansons = []

    def titre(self) -> str:
        return self._titre

    def duree_totale(self) -> float:
        total = 0.0
        for c in self._chansons:
            total += c._duree   # accès direct à l'attribut privé — pas idéal
        return total
    
    def nombre_pistes(self) -> int:
        return len(self._chansons)   # suppose que chaque élément est une Chanson

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self.duree_totale()), 60)
        print(f"{prefix}💿 {self._titre} — {self._artiste}  ({mins}:{secs:02d} / {self.nombre_pistes()} pistes)")
        for c in self._chansons:
            c.afficher(indent + 1)

# ============================================================
# Playlist
# ============================================================
'''
class Playlist:
    def __init__(self, nom: str):
        self._nom      = nom
        self._elements = []   # peut contenir des Chanson, Album ou Playlist

    @property
    def nom(self) -> str:
        return self._nom

    def ajouter(self, element) -> None:
        self._elements.append(element)

    def duree_totale(self) -> float:
        total = 0.0
        for e in self._elements:
            if isinstance(e, Chanson):
                total += e._duree
            elif isinstance(e, Album):
                total += e.duree_totale()
            elif isinstance(e, Playlist):
                # Imbrication d'un seul niveau — ne fonctionne pas au-delà
                for sous_e in e._elements:
                    if isinstance(sous_e, Chanson):
                        total += sous_e._duree
                    elif isinstance(sous_e, Album):
                        total += sous_e.duree_totale()
        return total

    def nombre_pistes(self) -> int:
        count = 0
        for e in self._elements:
            if isinstance(e, Chanson):
                count += 1
            elif isinstance(e, Album):
                count += len(e._chansons)
            elif isinstance(e, Playlist):
                # Imbrication d'un seul niveau — ne fonctionne pas au-delà
                for sous_e in e._elements:
                    if isinstance(sous_e, Chanson):
                        count += 1
                    elif isinstance(sous_e, Album):
                        count += len(sous_e._chansons)
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self.duree_totale()), 60)
        print(f"{prefix}📋 Playlist : {self._nom}  ({mins}:{secs:02d} / {self.nombre_pistes()} pistes)")
        for e in self._elements:
            e.afficher(indent + 1)
'''
class Playlist:
    def __init__(self, titre: str):
        self._nom = nom
        self.elements = []

    def titre(self) -> str:
        return self._titre
    
    def ajouter(self, element) -> None:
        self._elements.append(element)
    
    def duree_totale(self) -> None:
        total = 0.0
        for e in self._elements:
            if isinstance(e, Chanson):
                total += e._duree
            elif isinstance(e, Album):
                total += e.duree_totale()
            elif isinstance(e, Playlist):
                # Imbrication d'un seul niveau — ne fonctionne pas au-delà
                for sous_e in e._elements:
                    if isinstance(sous_e, Chanson):
                        total += sous_e._duree
                    elif isinstance(sous_e, Album):
                        total += sous_e.duree_totale()
        return total

    def nombre_pistes(self) -> int:
        count = 0
        for e in self._elements:
            if isinstance(e, Chanson):
                count += 1
            elif isinstance(e, Album):
                count += len(e._chansons)
            elif isinstance(e, Playlist):
                # Imbrication d'un seul niveau — ne fonctionne pas au-delà
                for sous_e in e._elements:
                    if isinstance(sous_e, Chanson):
                        count += 1
                    elif isinstance(sous_e, Album):
                        count += len(sous_e._chansons)
        return count
    
    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self.duree_totale()), 60)
        print(f"{prefix}📋 Playlist : {self._nom}  ({mins}:{secs:02d} / {self.nombre_pistes()} pistes)")
        for e in self._elements:
            e.afficher(indent + 1)

# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":
    # Chansons
    s1 = Chanson("Bohemian Rhapsody", "Queen",   354.0)
    s2 = Chanson("We Will Rock You",  "Queen",   122.0)
    s3 = Chanson("Thriller",          "Jackson", 358.0)
    s4 = Chanson("Billie Jean",       "Jackson", 294.0)
    s5 = Chanson("Hotel California",  "Eagles",  391.0)

    # Album
    album_queen = Album("Greatest Hits", "Queen")
    album_queen.ajouter(s1)
    album_queen.ajouter(s2)

    album_jackson = Album("Thriller", "Michael Jackson")
    album_jackson.ajouter(s3)
    album_jackson.ajouter(s4)

    # Playlist simple
    ma_playlist = Playlist("Soirée Classic Rock")
    ma_playlist.ajouter(album_queen)
    ma_playlist.ajouter(album_jackson)
    ma_playlist.ajouter(s5)

    # Playlist imbriquée (1 niveau — fonctionne mais c'est fragile)
    mega_playlist = Playlist("Méga soirée")
    mega_playlist.ajouter(ma_playlist)
    mega_playlist.ajouter(s5)

    # Affichage
    mega_playlist.afficher()
    print()
    print(f"Durée totale : {mega_playlist.duree_totale():.0f} s")
    print(f"Nombre de pistes : {mega_playlist.nombre_pistes()}")