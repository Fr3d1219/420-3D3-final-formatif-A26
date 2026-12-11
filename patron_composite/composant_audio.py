from abc import ABC, abstractmethod

class ComposantAudio(ABC):

    @abstractmethod
    def nombre_pistes(self) -> int:
        pass

    @abstractmethod
    def duree_totale(self) -> float:
        pass
    
    @abstractmethod
    def afficher(self, indent: int = 0) -> None:
        pass
