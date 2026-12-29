"""Búsqueda por producto punto con vectores semánticos definidos a mano."""

import argparse
import re
import unicodedata

import numpy as np


DOCUMENTOS = (
    "Implementación de agentes autónomos y automatización",
    "Las mejores fragancias de diseñador con notas cítricas",
    "Uso de Python y Docker para flujos de trabajo",
    "Proyección y longevidad en perfumes de lujo",
)

# Cada fila corresponde a un documento. Columnas: tecnología, perfumería y
# aspectos prácticos (herramientas de trabajo o rendimiento de un perfume).
MATRIZ = np.array([
    [0.8, 0.1, 0.2],
    [0.1, 0.9, 0.1],
    [0.7, 0.2, 0.3],
    [0.0, 0.8, 0.2],
])

PERFILES = (
    ({"ia", "programar", "agentes", "automatizacion", "inteligencia"}, [0.9, 0.1, 0.2]),
    ({"python", "docker", "flujos", "herramientas"}, [0.5, 0.0, 0.9]),
    ({"perfume", "perfumes", "fragancia", "fragancias", "citricas"}, [0.0, 0.9, 0.1]),
    ({"longevidad", "proyeccion", "duracion", "lujo"}, [0.0, 0.4, 0.9]),
)


def vectorizar(consulta: str) -> np.ndarray:
    """Promedia una vez cada perfil que coincide con la consulta."""
    texto = unicodedata.normalize("NFD", consulta.casefold())
    texto = "".join(letra for letra in texto if not unicodedata.combining(letra))
    palabras = set(re.findall(r"\w+", texto))
    perfiles = [vector for claves, vector in PERFILES if claves & palabras]
    if not perfiles:
        raise ValueError("Usa al menos un término conocido, como IA, Python o perfumes.")
    return np.mean(perfiles, axis=0)


def buscar(consulta: str) -> list[tuple[str, float]]:
    """Ordena por producto punto y conserva el orden original en los empates."""
    puntuaciones = MATRIZ @ vectorizar(consulta)
    indices = np.argsort(-puntuaciones, kind="stable")
    return [(DOCUMENTOS[i], float(puntuaciones[i])) for i in indices]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("consulta", nargs="*", help="Texto de la búsqueda")
    args = parser.parse_args()
    consulta = " ".join(args.consulta) if args.consulta else "Quiero aprender a programar IA"
    try:
        resultados = buscar(consulta)
    except ValueError as error:
        parser.error(str(error))

    print(f"Consulta: {consulta}")
    for posicion, (documento, puntuacion) in enumerate(resultados, start=1):
        print(f"{posicion}. {puntuacion:.4f}  {documento}")


if __name__ == "__main__":
    main()