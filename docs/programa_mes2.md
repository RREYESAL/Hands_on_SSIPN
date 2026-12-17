# Mes 2: Estadística y fits con zfit

Al final del mes 2 ajustas tú solo signal + background con un extended unbinned fit y demuestras con toys que el fit no tiene bias y que sus errores son correctos. Todo corre en una laptop con conda o en Google Colab con los candidatos μ⁺μ⁻ que seleccionaste en el mes 1.

## Resumen del mes

El mes tiene 4 semanas (5 a 8) de unas 20 h cada una. Igual que en el mes 1, cada ejercicio trae una **verificación** escrita en el notebook: no la borres ni relajes sus tolerancias.

| Semana | Tema | Entregable |
| --- | --- | --- |
| 5 | Likelihood vs χ² | `notebooks/mes2/04_chi2_vs_nll.ipynb` y `data/candidatos_dimuon.root` (en tu máquina, no en git) |
| 6 | Modelos de signal y background en zfit | `notebooks/mes2/05_zfit_extendido.ipynb` con gráficas de fit y pulls |
| 7 | Validación con toys | `notebooks/mes2/06_toys.ipynb`: mean y width de los pulls con su incertidumbre |
| 8 | Control channel del grupo (o ψ(2S) de respaldo) | Presentación de 10 min: yields, parámetros y pulls; `06b_psi2s_restricciones.ipynb` si se usa el respaldo |

**Reglas fijas del mes** (las mismas del mes 1)

- Ritmo: lunes push a tu branch + bitácora, martes revisión asíncrona, miércoles reunión de 30 min.
- Trabajas en tu branch `alumno-<nombre>`; nunca merge ni PR hacia `main`. Para recibir el material del mes 2: `git fetch origin` y `git merge origin/main` en tu branch.
- Los datos intermedios van en archivos `.root` en `data/`: los candidatos como branches de un `TTree` (`Candidatos`) y los resultados de los toys también (`Toys`). Los parámetros de un fit van en YAML (`data/ajuste_jpsi.yaml`). Nada de `data/` se sube a git.
- Toda gráfica de fit lleva el panel de pulls. Toda gráfica hecha con datos sintéticos lleva la etiqueta *Simulación sintética*.
- Toda función usada en dos notebooks se mueve a `src/hepss/`. Este mes: `hepss.io.guardar_candidatos`, `hepss.io.leer_candidatos` y `hepss.ajustes.grafica_ajuste` (esqueletos con su especificación).

## Datos

- Los notebooks del mes 2 leen `data/candidatos_dimuon.root`, que escribe el notebook 04 (E5.1) a partir del archivo DoubleMuParked 2012 del mes 1 con tus funciones `leer_muones` y `cuadrivectores`. Si esas funciones no están terminadas, termínalas primero.
- Sin red, el respaldo sintético del mes 1 funciona igual (`HEPSS_SINTETICO=1`). Los datos sintéticos no tienen final state radiation (FSR), así que el tail izquierdo del J/ψ es más corta que con datos reales.
- Librerías nuevas: `iminuit`, `scipy` y `zfit` (ya están en `environment.yml` y `requirements.txt`; la primera celda de cada notebook las instala en Colab). zfit usa TensorFlow: la primera vez tarda en importar.

## Semana 5: likelihood vs χ²

El entregable es `04_chi2_vs_nll.ipynb`: el peak del J/ψ ajustado con χ² sobre histogramas y con unbinned maximum likelihood, y una gráfica de cómo cambia el número de eventos de signal con el número de bins.

Lecturas: revisión de *Statistics* del [PDG](https://pdg.lbl.gov) (secciones de maximum likelihood y mínimos cuadrados); G. Cowan, *Statistical Data Analysis*, capítulos 6 y 7; documentación de `iminuit.cost`.

| Ejercicio | Qué hacer | Verificación |
| --- | --- | --- |
| E5.1 | Seleccionar pares μ⁺μ⁻ (exactamente 2 muones de carga opuesta) en 2 M eventos y guardar los de 2.6 < mμμ < 4.2 GeV en `data/candidatos_dimuon.root`: `TTree` `Candidatos` con branches `masa`, `pt`, `pt1`, `eta1`, `pt2`, `eta2`, y el origen de los datos | Es un `TTree` con esas branches, más de 20 000 candidatos y el máximo en el J/ψ |
| E5.2 | Implementar `hepss.io.guardar_candidatos` y `hepss.io.leer_candidatos` | Ida y vuelta de un archivo de prueba; lectura con rango de masa |
| E5.3 | Escribir la pdf Gauss + exponencial normalizada en la ventana 2.95–3.25 GeV y su acumulada extendida | La integral en la ventana es 1 para varios valores de los parámetros |
| E5.4 | Extended unbinned fit (`ExtendedUnbinnedNLL`) de 2000 candidatos con iminuit; HESSE y MINOS; profile likelihood en la masa | Fit válido, ns + nb = N, mu a menos de 10 MeV de la masa del J/ψ, MINOS ≈ HESSE |
| E5.5 | Ajustar con χ² de Neyman y con binned likelihood para 10 a 400 bins; tabla y gráfica de ns contra número de bins | La binned likelihood coincide con la unbinned; el χ² con 200 bins subestima ns en más de 2σ |

Preguntas para la bitácora: ¿por qué el intervalo de 1σ es Δ(−2 ln L) = 1? ¿Por qué el χ² de Neyman subestima el signal con pocos eventos por bin y qué pasa con los bins vacíos?

## Semana 6: modelos de signal y background en zfit

El entregable es `05_zfit_extendido.ipynb`: extended fit de todos los candidatos del J/ψ con cuatro modelos, cada uno con su gráfica de pulls, la tabla de comparación y el modelo nominal guardado.

Lecturas: tutoriales de [zfit](https://zfit.readthedocs.io) (*Introduction*, *Extended fits*, *Composite models*); definición de la función Crystal Ball (por ejemplo en la documentación de zfit) y por qué se usa para peaks con radiation.

| Ejercicio | Qué hacer | Verificación |
| --- | --- | --- |
| E6.1 | Leer los candidatos con `leer_candidatos` y crear `zfit.Space` y `zfit.Data` | El número de eventos en zfit coincide con el del `TTree` |
| E6.2 | Extended fit Gauss + exponencial con `ExtendedUnbinnedNLL` y errores de Hesse | Fit válido; Ns + Nb = N |
| E6.3 | Implementar `hepss.ajustes.grafica_ajuste`: datos, modelo, componentes y panel de pulls | Devuelve un pull por bin y guarda la figura |
| E6.4 | Ajustar Crystal Ball + exponencial, doble CB + exponencial y doble CB + Chebyshev (n de los tails fijos en 10); tabla con Ns, χ²/ndf de los pulls y ΔNLL | Todos válidos; la doble CB describe mejor el peak que la Gaussiana |
| E6.5 | Ajustar Gauss + exponencial por separado con los dos muones en el barrel (\|η\| < 0.9) y en los endcaps (\|η\| > 1.2) | El width en los endcaps es mayor que en el barrel |
| E6.6 | Comparar Ns entre modelos: forma del background (exponencial vs Chebyshev) y tails del signal (CB vs doble CB), contra el error estadístico | Explicas cuáles diferencias cuentan como systematic y por qué |
| E6.7 | Guardar los parámetros del modelo nominal en `data/ajuste_jpsi.yaml` | El YAML tiene valores y errores de todos los parámetros |

Preguntas para la bitácora: ¿qué patrón de pulls deja un modelo de signal demasiado estrecho en los tails? ¿Por qué la suma de los candidatos de todo el detector no es una Gaussiana?

## Semana 7: validación con toys

El entregable es `06_toys.ipynb`: 500 toys del modelo nominal, el `TTree` de resultados `data/toys_jpsi.root` y la distribución de pulls de los yields con mean y width ± error.

Lecturas: sección de toys de los tutoriales de zfit (`create_sampler`, `resample`); concepto de coverage en la revisión de *Statistics* del PDG.

| Ejercicio | Qué hacer | Verificación |
| --- | --- | --- |
| E7.1 | Construir el modelo de referencia (doble CB con tails fijos del YAML + exponencial) y ajustarlo a 10 000 candidatos | Fit válido; flotan solo mu, sigma, lam, Ns y Nb |
| E7.2 | Generar y reajustar 500 toys extended, regresando los parámetros a su valor verdadero antes de cada toy; guardar los resultados en un `TTree` | 500 entradas; al menos 98 % de fits válidos |
| E7.3 | Pulls de Ns y unbinned Gaussian fit de su distribución | Mean compatible con 0 y width compatible con 1 (verificación a 3σ; se discute a 1–2σ) |
| E7.4 | Pulls de Nb, mu y sigma; coverage de Ns | El coverage de ±1σ es compatible con 68 % |
| E7.5 | (Opcional) Toys generados con la doble CB y ajustados con una Gaussiana | Explicas el bias y lo relacionas con E6.6 |

**Criterio de éxito (punto de control de la semana 8):** mean de los pulls compatible con 0 y width compatible con 1, ambos dentro de su incertidumbre estadística (1/√N_toys para el mean y aproximadamente 1/√(2 N_toys) para el width).

## Semana 8: control channel del grupo

Si ya tienes la cuenta de cómputo y el acceso al repositorio del grupo: correr el framework de fit del grupo sobre Bs → J/ψ φ, con Gaussian constraints sobre los parámetros de los tails (el supervisor da las instrucciones). Si todavía no, se hace el respaldo con el peak ψ(2S) de Open Data en `06b_psi2s_restricciones.ipynb`:

| Ejercicio | Qué hacer | Verificación |
| --- | --- | --- |
| E8.1 | Fit doble CB + exponencial del ψ(2S) (3.45 a 3.95 GeV) con los tails libres | Fit válido |
| E8.2 | Mismo fit con Gaussian constraint de `alphaL` y `alphaR` a los valores del J/ψ | El error de Ns no crece; los pulls del constraint están dentro de ±3 |
| E8.3 | Ratio de yields ψ(2S)/J/ψ con su error y ratio de widths | El ratio de widths es parecido al ratio de masas; explicas por qué |

Presentación de 10 min: selección y `TTree`, modelo nominal y alternativas con pulls, resolution por región de η, toys y, si aplica, el constrained fit.

## Punto de control y preguntas del mes

Pasas al mes 3 si el extended fit de la semana 6 es válido con pulls razonables, los pulls de los toys de la semana 7 cumplen el criterio y respondes bien al menos 6 de estas 8 preguntas en la reunión de la semana 8. Si no, se toma una semana de refuerzo.

1. ¿Qué diferencia hay entre un fit de χ² y uno de maximum likelihood, y cuándo dan lo mismo?
2. ¿Qué añade el término extended al likelihood y por qué hace falta para medir un número de eventos?
3. ¿Por qué Δ(−2 ln L) = 1 da el intervalo de 1σ? ¿Cuándo difieren MINOS y HESSE?
4. ¿Qué es un pull y qué indica un mean distinto de 0? ¿Y un width distinto de 1?
5. ¿Qué prueban los toys y qué no prueban?
6. ¿Por qué el peak del J/ψ tiene tail a la izquierda con datos reales?
7. ¿Por qué la resolution en masa es distinta en el barrel y en los endcaps, y por qué crece con la masa de la resonancia?
8. ¿Qué es un Gaussian constraint y de dónde sale su width?
