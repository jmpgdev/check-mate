# Check Mate
## Introducción

Analisis de partidas de Ajedrez de plataformas online (Chess.com, etc.)

## Objetivos

1. *Reunir tus partidas:* fecha, color, apertura, ritmo, resultado, rating del rival y jugadas.
2. *Ver dónde pierdes:* porcentaje de puntos por color, apertura y ritmo, siempre con el número de partidas al lado.
3. *Encontrar el momento crítico:* en cada derrota, la jugada que más empeoró tu posición según un motor.
4. *Ponerle causa al error:* etiquetas a mano unas 30 posiciones, que es lo que más ajedrez te enseña.
5. *Entrenar con tus errores:* ves la posición, respondes y luego miras la solución. Las falladas vuelven a los pocos días.
6. *Comprobar si mejoras:* repites los pasos 2 y 4 cada mes y comparas.

## Como usar

### Preparación

El entorno se prepara con `uv`. Sigue la guía [Cómo preparar el entorno](docs/how-to-set-up-environment.md).


### Descargar Partidas

```uv run scripts/download.py {player-name}```
