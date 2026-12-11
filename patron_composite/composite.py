from patron_composite.composant_audio.py import ComposantAudio

class Composite(ComposantAudio):
    def __init__(self, enfants):
        self._enfants = []

    def titre(self) -> str:
        return self._titre
    
    def ajouter(self, element) -> None:
        self._elements.append(element)

    @abstractmethod
    def duree_totale(self) -> None:
        pass
    
    @abstractmethod
    def nombre_pistes(self) -> int:
        pass
    
    @abstractmethod
    def afficher(self, indent: int = 0) -> None:
        pass