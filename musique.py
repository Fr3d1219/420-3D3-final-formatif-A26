# ============================================================
# musique.py
# Système de gestion de musique — SoundBox
# ============================================================
# Ce code a été écrit rapidement. Il fonctionne, mais il est
# difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================
from abc import ABC, abstractmethod
class ComposantAudio(ABC):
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
# Chanson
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


class Composite(ComposantAudio):
    def __init__(self):
        self._enfants = []

    def ajouter(self, composant: ComposantAudio) -> None:
        self._enfants.append(composant)

    def duree_totale(self) -> float:
        total = 0.0
        for e in self._enfants:
            total += e.duree_totale()
        return total

    def nombre_pistes(self) -> int:
        count = 0
        for e in self._enfants:
            count += e.nombre_pistes()
        return count

    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        mins, secs = divmod(int(self.duree_totale()), 60)
        print(f"{prefix}📋 {self.__class__.__name__}  ({mins}:{secs:02d} / {self.nombre_pistes()} pistes)")
        for e in self._enfants:
            e.afficher(indent + 1)
# ============================================================
# Album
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



# ============================================================
# Playlist
# ============================================================
class Playlist(Composite):
    def __init__(self, nom: str):
        super().__init__()
        self._nom      = nom


    @property
    def nom(self) -> str:
        return self._nom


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
