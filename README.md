# Servicio social: análisis de datos y ML en física de altas energías

Repositorio de trabajo del servicio social (6 meses, unas 20 h/semana) en el grupo de física de altas energías experimental (CMS, análisis de decays de mesones Bs). Todo el trabajo es en Python con el ecosistema [Scikit-HEP](https://scikit-hep.org) y corre con CMS Open Data o con datos sintéticos, sin cuentas de CERN.

| Mes | Tema | Programa |
| --- | --- | --- |
| 1 | Fundamentos y CMS Open Data: uproot, awkward, invariant mass, selecciones | [docs/programa_mes1.md](docs/programa_mes1.md) |
| 2 | Estadística y fits con zfit: χ² vs likelihood, extended fits, toys | [docs/programa_mes2.md](docs/programa_mes2.md) |
| 3 | Machine learning: BDT con XGBoost, validación, cut óptimo | por publicar |
| 4–5 | Proyecto dentro del análisis del grupo | por definir con el supervisor |
| 6 | Cierre, documentación e informe final | por definir |

## Cómo instalar

Hay dos rutas equivalentes. Elige una en la semana 0 y anótala aquí abajo.

**Ruta A: laptop con conda**

```bash
# 1. Instalar Miniforge: https://github.com/conda-forge/miniforge
git clone https://github.com/RREYESAL/Hands_on_SSIPN.git
cd Hands_on_SSIPN
conda env create -f environment.yml     # crea el entorno hep-ss e instala hepss con pip install -e .
conda activate hep-ss
nbstripout --install                    # quita las salidas de los notebooks al hacer commit
jupyter lab
```

**Ruta B: Google Colab**

Abre un notebook de `notebooks/mes1/` en Colab (*Archivo → Abrir cuaderno → GitHub*) y corre la primera celda: instala las librerías, clona el repositorio y deja `hepss` importable. Antes de correrla, pon el nombre de tu branch personal en `RAMA` (ver abajo) para que Colab clone tu branch y no `main`.

Ruta elegida: _(completar en la semana 0)_

## Cómo trabajar

Este repositorio lo usan varios estudiantes a la vez y cada quien avanza a su ritmo, así que **cada estudiante trabaja en su propia branch** y nadie hace merge ni *pull request* hacia `main`. `main` solo tiene el material del programa y lo actualiza el supervisor.

Una sola vez, al empezar (semana 0):

```bash
git clone https://github.com/RREYESAL/Hands_on_SSIPN.git
cd Hands_on_SSIPN
git switch -c alumno-<tu-nombre>          # por ejemplo alumno-ana
git push -u origin alumno-<tu-nombre>
```

Para poder hacer push necesitas que el supervisor te agregue como colaborador del repositorio. En Colab, crea la branch desde la web de GitHub (botón de branches → *Create branch* a partir de `main`).

Cada semana:

1. Trabaja siempre en tu branch (`git switch alumno-<tu-nombre>`; `git status` te dice en cuál estás).
2. Abre el notebook de la semana y completa las celdas marcadas con `# TODO`. Las celdas de **verificación** (con `assert`) ya están escritas: no las borres ni cambies las tolerancias.
3. Si una verificación falla, intenta corregirlo tú primero. Si sigue fallando, anótalo en `bitacora.md` en *qué no entendí*.
4. El lunes: entrada nueva en `bitacora.md`, commit con las salidas limpias y un mensaje `Semana NN: ...`, y `git push` a tu branch. El supervisor revisa tu branch en GitHub y deja comentarios en los commits.
5. Cuando una función se usa en dos notebooks, se mueve a `src/hepss/`. Algunas ya tienen un esqueleto con su especificación (`raise NotImplementedError`): impleméntalas cuando el programa lo pida.
6. Cuando el supervisor agregue material nuevo a `main` (por ejemplo, el mes 2), tráelo a tu branch con `git fetch origin` y `git merge origin/main`.

## Datos

`hepss.io.abrir_events` intenta leer CMS Open Data por HTTPS (y por XRootD si `fsspec-xrootd` está instalado). Si no puede (sin red, servidor caído, rutas sin configurar), genera una vez un archivo sintético en `data/` con las mismas branches, avisa con un warning y las gráficas llevan la etiqueta *Simulación sintética*. Para forzar los datos sintéticos: `HEPSS_SINTETICO=1`.

Las rutas de las muestras están en `configs/datos.yaml`. Nunca se suben datos ni archivos `.root` al repositorio.

Los resultados intermedios se guardan en archivos `.root` dentro de `data/` (que git ignora): las variables por evento o por candidato como *branches* de un `TTree` (con `uproot.recreate` y `f.mktree(...)`) y los histogramas como `TH1` (`f["h_masa"] = h`). Así se leen igual con uproot o con ROOT.

## Estructura

```text
├── README.md            # este archivo
├── environment.yml      # ruta A (conda)
├── requirements.txt     # ruta B (Colab), mismas librerías
├── pyproject.toml       # hace instalable el paquete hepss
├── bitacora.md          # entrada semanal
├── docs/                # programa de cada mes y textos (contexto.md, ...)
├── notebooks/
│   ├── mes1/            # 00_entorno_y_contexto, 01_intro_uproot, 02_masa_invariante, 03_seleccion
│   ├── mes2/            # 04_chi2_vs_nll, 05_zfit_extendido, 06_toys, 06b_psi2s_restricciones
│   └── mes3/
├── src/hepss/           # funciones reutilizables (lectura, cinemática, selección, gráficas)
├── configs/             # cuts y rutas en YAML, no en el código
├── data/                # ignorado por git
└── plots/               # ignorado por git
```

## Reglas de git

- Una branch por estudiante (`alumno-<nombre>`); nunca merge ni *pull request* hacia `main`, y nunca push a la branch de otra persona.
- Nunca subir datos ni archivos ROOT; sí subir notebooks con las salidas limpias.
- Nada de rutas absolutas de tu computadora en el código.

## Terminología

Para entender el código de análisis del grupo (RDataFrame, selección con matching, fit de masa con zfit) lee [docs/guia_codigo_grupo.md](docs/guia_codigo_grupo.md).

El material está en español, pero los términos técnicos de física de partículas se dejan en inglés, como se usan en el grupo, en CMS y en la literatura. Así reconoces los términos cuando leas papers, código del grupo o documentación de ROOT, zfit y Scikit-HEP.

<!-- terminologia:off -->
| Se escribe | En lugar de |
|---|---|
| likelihood, maximum likelihood, binned / unbinned, extended | verosimilitud, máxima verosimilitud, binneado / sin binear, extendido |
| fit | ajuste |
| signal, background | señal, fondo |
| mean, median, width, bias, coverage | media, mediana, anchura, sesgo, cobertura |
| peak, tail | pico, cola |
| cut, cutflow, efficiency, weight, mass window | corte, flujo de cortes, eficiencia, peso, ventana de masa |
| tree, branch | árbol, rama (de un TTree o de git) |
| invariant mass, pseudorapidity, isolation, impact parameter, vertex | masa invariante, pseudorrapidez, aislamiento, parámetro de impacto, vértice |
| barrel, endcap, muon chambers, resolution, acceptance, threshold | barril, tapa, cámaras de muones, resolución, aceptancia, umbral |
| decay, lifetime, branching fraction, cross section, final state radiation | decaimiento, vida media, fracción de decaimiento, sección eficaz, radiación de estado final |
| Gaussian constraint, toy, pull, yield, control channel | restricción gaussiana, pseudoexperimento, residuo normalizado, rendimiento, canal de control |
<!-- terminologia:on -->

Los nombres de variables y funciones en el código (`media`, `anchura`, `sigma_barril`, `hepss.ajustes`...) se quedan como están para no romper las verificaciones.
