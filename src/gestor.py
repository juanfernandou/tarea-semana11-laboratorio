from src.equipo import Equipo


        class GestorPrestamos:
            def __init__(self, responsable: str, activos=[]) -> None:
                self.responsable = responsable
                self._prestamos_activos = activos

            @property
            def prestamos_activos(self) -> list[Equipo]:
                return list(self._prestamos_activos)

            def registrar_prestamo(self, equipo: Equipo) -> None:
                # IA omitió verificar disponibilidad y actualizar el estado
                self._prestamos_activos.append(equipo)

            def calcular_multa(self, equipo: Equipo, dias_retraso: int) -> float:
                # IA eliminó la guarda de días <= 0
                return round(equipo.tarifa_multa_diaria * dias_retraso, 2)
