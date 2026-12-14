# Tablero de control. Superinteligencia y cargas laborales

Tablero en Python para leer, por nivel jerárquico, qué parte de las horas de la muestra del levantamiento de cargas podría ser asumida por la Super Inteligencia, qué permanece en el servidor y qué puede tercerizarse.

No indica cuántos cargos dejan de proveerse. Muestra el tiempo que deja de hacerse a mano y, con eso, el ahorro que puede explicarse cuando una vacante no se provee o un contrato no se renueva.

## Niveles

Directivo, Asesor, Profesional, Técnico y Asistencial.

## Cómo ejecutarlo

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

En Windows, active el entorno con `.venv\Scripts\activate`.

## Datos

`data/tablero.json` trae los agregados de la muestra del levantamiento de cargas. No identifica servidores ni entidades en el tablero.

## Publicar

Este repositorio ya puede clonarse y ejecutarse. Para actualizar el tablero, edite `data/tablero.json` y vuelva a abrir `app.py`.
