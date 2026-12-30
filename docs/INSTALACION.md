# Instalación y publicación

## 1. Subir el paquete a GitHub

Extrae el archivo de distribución y trabaja en el directorio `software-testing-skill`. Debe contener README.md, .github, skills, evals, scripts y tests. Conserva los archivos ocultos, incluidos .github, .gitignore y .gitattributes.

Crea un repositorio vacío en [github.com/new](https://github.com/new), sin inicializarlo con otro README ni licencia. Nombre recomendado `software-testing-skill`. Recomendamos visibilidad privada hasta decidir condiciones de distribución y revisar los materiales. No publiques los resultados reales de evaluación, tokens, datos del usuario o copias restringidas.

### Opción A: interfaz web

En el repositorio vacío, añade los archivos extraídos mediante la función de carga de archivos. Comprueba en la vista final que **.github/workflows/ci.yml** y los demás archivos ocultos están incluidos; si tu interfaz de carga no conserva la estructura, utiliza Git. GitHub Actions necesita los archivos en las rutas correctas, no un ZIP almacenado en el repositorio.

### Opción B: Git desde la raíz extraída

Requiere Git instalado, autenticación de escritura en GitHub y un repositorio remoto vacío. Comprueba que no estás dentro de otro repositorio antes de inicializar.

```bash
git init -b main
git add .
git status --short
git diff --cached --stat
git commit -m "Software Testing Skill v1.0.0"
git remote add origin https://github.com/TU_USUARIO/software-testing-skill.git
git push -u origin main
```

Sustituye el usuario/organización y repositorio por los reales. Si ya hay un repositorio local o remoto con contenido, no vuelvas a inicializar ni fuerces el push: integra los archivos y revisa conflictos. Los comandos no incluyen credenciales; usa el mecanismo autorizado de GitHub.

Una vez comprobada la primera ejecución de Actions, puedes crear voluntariamente el tag inicial:

```bash
git tag -a v1.0.0 -m "Software Testing Skill v1.0.0"
git push origin v1.0.0
```

Crear un tag no publica por sí solo un GitHub Release. Puedes crear un release desde GitHub, usando el tag y las notas del CHANGELOG. No marcas un release como validado en GitHub hasta comprobar Actions.

Fuente: [Adding locally hosted code to GitHub](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github).

## 2. Instalar en Codex desde GitHub

En un cliente de Codex con el Skill Installer disponible, escribe en el chat (no en la shell):

```text
$skill-installer install https://github.com/TU_USUARIO/software-testing-skill/tree/main/skills/software-testing
```

Para una versión fijada, sustituye `main` por un tag ya publicado (por ejemplo `v1.0.0`) o una referencia admitida por el instalador. Si la Skill es privada, se necesita acceso autorizado de lectura del cliente. Comprueba el nombre y la versión; si ya existe una Skill con ese nombre, no sobrescribas a ciegas. El mecanismo de actualización depende del cliente y no se presume sincronización automática.

Fuente: [Build skills — Install curated skills for local use](https://learn.chatgpt.com/docs/build-skills), [openai/skills](https://github.com/openai/skills).

## 3. Instalación local manual (alternativa)

Requiere acceso a la copia extraída o a un clon del repositorio y a una ubicación de Skills reconocida por tu cliente. Copia **la carpeta completa** `skills/software-testing`, no solo SKILL.md.

- Personal para Codex local: `~/.agents/skills/software-testing/` (en Windows, dentro de tu carpeta de usuario).
- En un repositorio concreto: `<raíz-del-repositorio>/.agents/skills/software-testing/`.

Ejemplo POSIX desde el directorio de distribución, si el destino no existe:

```bash
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/software-testing" &&
  cp -R skills/software-testing "$HOME/.agents/skills/software-testing"
```

Si usas Windows, copia la carpeta desde el explorador o con el mecanismo de copia equivalente. Si ya hay una copia personal instalada, revisa diferencias y decide si actualizarla; evita dos Skills con el mismo nombre. Mantén juntos SKILL.md, agents/, assets/ y references/. No copies evals/ a la ubicación de instalación.

Abre una sesión de Codex en el entorno objetivo, comprueba el selector de Skills y ejecuta la petición de ayuda. Si el cliente no detecta una instalación confirmada, refresca la vista o abre una sesión nueva; comprueba el entorno y la ruta. Una Skill local no se comparte automáticamente con otra máquina o un entorno remoto.

Fuente: [Where Codex loads local skills](https://learn.chatgpt.com/docs/build-skills).

## 4. ChatGPT

La Skill original ya está instalada como Skill personal en la cuenta donde fue creada. Este repositorio es una exportación portable; no modifica ni sustituye esa instalación. Si el entorno de ChatGPT muestra la Skill, selecciónala mediante `@` o pídela explícitamente por nombre. El registro de GitHub no equivale a instalarla en web/móvil: la disponibilidad depende del cliente y, para distribución más amplia, puede requerir un plugin.

Consulta [Build skills](https://learn.chatgpt.com/docs/build-skills) para las superficies disponibles y el empaquetado mediante plugins. No se incluye un plugin ni se publica en un directorio de plugins en esta distribución.

## 5. Comprobar la instalación

Invoca `$software-testing ayuda` en Codex. Debe reconocer nombre, modos y seis referencias propias más ayuda, sin ejecutar ni editar el proyecto. Si presenta respuestas genéricas, verifica que es la Skill correcta y que tiene la carpeta references/ íntegra.

Una instalación válida no prueba que todas las capacidades funcionen correctamente: utiliza las [evaluaciones independientes](../evals/README.md).
