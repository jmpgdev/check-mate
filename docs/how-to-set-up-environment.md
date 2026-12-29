# Cómo preparar el entorno de check-mate con uv

Con `uv` preparas el proyecto una sola vez. Después, `uv run` crea el `.venv` si falta, instala las dependencias y ejecuta el script, sin que tengas que activar nada.

## 1. Instalar uv (una vez por equipo)

En Windows, desde PowerShell:

```powershell
winget install --id=astral-sh.uv -e
```

En Mac, con Homebrew:

```bash
brew install uv
```

Si no usas Homebrew, sirve el [instalador oficial](https://docs.astral.sh/uv/getting-started/installation/):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Abre una consola nueva y comprueba que responde:

```bash
uv --version
```

No hace falta instalar Python aparte: si no encuentra una versión válida, `uv` la descarga.

## 2. Preparar el proyecto (una sola vez)

Hazlo en un solo equipo. El otro recibirá el resultado por Git.

1. Entra en la carpeta del proyecto:

    ```powershell
    cd P:\jmpgdev\check-mate
    ```

2. Crea el `pyproject.toml`, que hace el papel del `pom.xml`. Si ya existe, sáltate este paso:

    ```powershell
    uv init --bare --python 3.11
    ```

    El proyecto pide Python 3.11 como mínimo porque usa `StrEnum`. `uv` puede elegir una versión más nueva.

3. Añade las dependencias. `ruff` va con `--dev` porque solo se usa al desarrollar, como un `scope` de Maven:

    ```powershell
    uv add requests chess
    uv add --dev ruff
    ```

4. Comprueba que el script arranca:

    ```powershell
    uv run scripts/download.py Okypoky
    ```

5. Añade `.venv/` al `.gitignore` si no está, y sube los dos archivos nuevos:

    ```powershell
    git add pyproject.toml uv.lock .gitignore
    git commit -m "Preparar el entorno con uv"
    git push
    ```

`uv.lock` fija las versiones exactas y [debe ir en Git](https://docs.astral.sh/uv/guides/projects/). Si tenías un `requirements.txt`, comprueba que sus librerías están en `pyproject.toml` antes de borrarlo.

## 3. Usarlo cada día

En el otro equipo, instala `uv`, clona o actualiza el repositorio y usa los mismos comandos. El primer `uv run` crea allí el entorno.

| Quiero… | Comando |
| --- | --- |
| Descargar las partidas de un usuario | `uv run scripts/download.py Okypoky` |
| Revisar y corregir el código | `uv run ruff check --fix .` |
| Añadir una librería | `uv add nombre` |
| Quitar una librería | `uv remove nombre` |
| Actualizar una librería | `uv lock --upgrade-package nombre` |
| Preparar el entorno sin ejecutar nada | `uv sync` |

Cuando añadas, quites o actualices una librería, sube a Git `pyproject.toml` y `uv.lock`.

Zed [activa el `.venv` que detecta](https://zed.dev/docs/languages/python) en los terminales nuevos. Si acabas de crearlo, abre otro terminal.

## 4. Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| La consola no reconoce `uv` | Abre una consola nueva. Si sigue igual, reinicia Zed. |
| `VIRTUAL_ENV=… does not match the project environment path` | Nada: es un aviso. Tienes activo otro entorno, como `data-collect`, pero `uv` usa el de check-mate. Con `deactivate` desaparece. |
| `Project is already initialized` | Ya hay un `pyproject.toml`. Sigue con `uv add`. |
| `Project is missing a [project] table` | Tu `pyproject.toml` solo tiene configuración. Añade el bloque de abajo y repite `uv add`. |
| `ModuleNotFoundError` | Lanza el script con `uv run`, no con `python`. Si ya lo hacías, falta `uv add nombre`. |
| El entorno está roto | Borra la carpeta `.venv` y ejecuta `uv sync`. |

El bloque para un `pyproject.toml` sin tabla `[project]`:

```toml
[project]
name = "check-mate"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = []
```
