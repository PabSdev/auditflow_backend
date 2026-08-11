from dataclasses import dataclass


@dataclass(frozen=True)
class EmpresasSearchCriteria:
    nombre: str
    cnae: str
    poblacion: str
