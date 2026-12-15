# fuzzy-waffle

Un ejemplo mínimo de un agente con herramientas (*tool use*) usando el SDK de Python de Anthropic.
El script `agent_loop.py` le da a Claude dos herramientas, `get_weather` (clima de ejemplo) y
`calculate` (calculadora), y deja que el *tool runner* del SDK las llame hasta obtener la respuesta final.

## Requisitos

- Python 3.10 o superior (`python3 --version` para comprobarlo)
- Una clave de API de Anthropic. Puedes crearla en <https://console.anthropic.com/settings/keys>

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/elcacas-star/fuzzy-waffle.git
cd fuzzy-waffle
```

### 2. Crear y activar un entorno virtual

Un entorno virtual mantiene las dependencias de este proyecto separadas del resto de tu sistema.

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell)**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows (cmd)**

```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

Cuando el entorno está activo, verás `(.venv)` al principio de la línea de tu terminal.
Tendrás que activarlo de nuevo cada vez que abras una terminal nueva.

### 3. Instalar las dependencias

Con el entorno virtual activo:

```bash
pip install -r requirements.txt
```

### 4. Configurar `ANTHROPIC_API_KEY`

El SDK lee la clave de la variable de entorno `ANTHROPIC_API_KEY`.

**macOS / Linux**

```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

**Windows (PowerShell)**

```powershell
$env:ANTHROPIC_API_KEY = "sk-ant-..."
```

**Windows (cmd)**

```bat
set ANTHROPIC_API_KEY=sk-ant-...
```

Estos comandos solo valen para la terminal actual. Para que la variable quede guardada, añade la
línea `export` a tu `~/.bashrc` o `~/.zshrc` (macOS / Linux), o usa `setx ANTHROPIC_API_KEY "sk-ant-..."`
en Windows y abre una terminal nueva.

> **No subas tu clave al repositorio.** No la escribas dentro del código ni en ningún archivo que vayas a hacer commit.

## Uso

Con el entorno virtual activo y la clave configurada:

```bash
python agent_loop.py
```

El script le pregunta a Claude por el clima en París y Tokio y por el resultado de `42 * 17`.
Verás algo parecido a esto:

```
User: What's the weather in Paris and Tokyo? Also, what is 42 * 17?

Assistant: ...
```

Para hacer otra pregunta, cambia el texto que se pasa a `run_agent(...)` al final de `agent_loop.py`.
Para añadir herramientas, define otra función con el decorador `@beta_tool` (con su *docstring*,
que Claude usa como descripción) y agrégala a la lista `tools=[...]` dentro de `run_agent`.

## Solución de problemas

### `ModuleNotFoundError: No module named 'anthropic'`

Python no encuentra el paquete `anthropic` en el intérprete con el que ejecutas el script.
Casi siempre es por una de estas razones:

1. **El entorno virtual no está activo.** Actívalo (ver el paso 2) y vuelve a ejecutar el script.
   Debes ver `(.venv)` al principio de la línea.
2. **No instalaste las dependencias en ese entorno.** Con el entorno activo, ejecuta:

   ```bash
   pip install -r requirements.txt
   ```

3. **`pip` y `python` apuntan a intérpretes distintos.** Instala con el mismo Python que usas para ejecutar:

   ```bash
   python -m pip install -r requirements.txt
   python agent_loop.py
   ```

   Para ver qué intérprete se está usando:

   ```bash
   python -c "import sys; print(sys.executable)"
   ```

   La ruta debe estar dentro de la carpeta `.venv` del proyecto.
4. **Tu editor usa otro intérprete.** En VS Code, abre la paleta de comandos, elige
   *Python: Select Interpreter* y selecciona el de `.venv`. En PyCharm, configura el intérprete del
   proyecto en *Settings → Project → Python Interpreter*.

Para comprobar que el paquete quedó instalado:

```bash
python -c "import anthropic; print(anthropic.__version__)"
```

### `ImportError: cannot import name 'beta_tool' from 'anthropic'`

Tienes una versión del SDK demasiado antigua. `beta_tool` y el *tool runner* requieren
`anthropic` 0.68.0 o posterior. Actualiza con:

```bash
python -m pip install --upgrade anthropic
```

### Error de autenticación (`AuthenticationError` o error 401)

La variable `ANTHROPIC_API_KEY` no está definida en la terminal donde ejecutas el script, o la clave
no es válida. Revisa el paso 4 y comprueba que la variable existe:

```bash
# macOS / Linux
echo $ANTHROPIC_API_KEY
```

```powershell
# Windows (PowerShell)
echo $env:ANTHROPIC_API_KEY
```
