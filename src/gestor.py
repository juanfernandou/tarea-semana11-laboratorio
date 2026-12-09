from src.equipo import Equipo


        class GestorPrestamos:
            def __init__(self, responsable: str) -> None:
                self.responsable = responsable
                self._prestamos_activos: list[Equipo] = []

            @property
            def prestamos_activos(self) -> list[Equipo]:
                return list(self._prestamos_activos)

            def registrar_prestamo(self, equipo: Equipo) -> None:
                if not equipo.disponible:
                    raise ValueError(f"El equipo {equipo.codigo} no está disponible.")
                equipo.disponible = False
                self._prestamos_activos.append(equipo)

            def calcular_multa(self, equipo: Equipo, dias_retraso: int) -> float:
                if dias_retraso <= 0:
                    return 0.0
                return round(equipo.tarifa_multa_diaria * dias_retraso, 2)

            def generar_resumen_turno(self) -> str:
                return f"Responsable: {self.responsable} | Equipos prestados: {len(self._prestamos_activos)}"
