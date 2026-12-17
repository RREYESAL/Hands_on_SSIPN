# Mes 2: Estadística y ajustes con zfit

Al final del mes 2 ajustas tú solo señal más fondo con un ajuste extendido sin binear y demuestras con toys que el ajuste no tiene sesgo y que sus errores son correctos. Todo corre en una laptop con conda o en Google Colab con los candidatos μ⁺μ⁻ que seleccionaste en el mes 1.

## Resumen del mes

El mes tiene 4 semanas (5 a 8) de unas 20 h cada una. Igual que en el mes 1, cada ejercicio trae una **verificación** escrita en el notebook: no la borres ni relajes sus tolerancias.

| Semana | Tema | Entregable |
| --- | --- | --- |
| 5 | Verosimilitud vs χ² | `notebooks/mes2/04_chi2_vs_nll.ipynb` y `data/candidatos_dimuon.root` (en tu máquina, no en git) |
| 6 | Modelos de señal y fondo en zfit | `notebooks/mes2/05_zfit_extendido.ipynb` con gráficas de ajuste y pulls |
| 7 | Validación con toys | `notebooks/mes2/06_toys.ipynb`: media y anchura de los pulls con su incertidumbre |
| 8 | Canal de control del grupo (o ψ(2S) de respaldo) | Presentación de 10 min: yields, parámetros y pulls; `06b_psi2s_restricciones.ipynb` si se usa el respaldo |

**Reglas fijas del mes** (las mismas del mes 1)

- Ritmo: lunes push a tu rama + bitácora, martes revisión asíncrona, miércoles reunión de 30 min.
- Trabajas en tu rama `alumno-<nombre>`; nunca merge ni PR hacia `main`. Para recibir el material del mes 2: `git fetch origin` y `git merge origin/main` en tu rama.
- Los datos intermedios van en archivos `.root` en `data/`: los candidatos como branches de un `TTree` (`Candidatos`) y los resultados de los toys también (`Toys`). Los parámetros de un ajuste van en YAML (`data/ajuste_jpsi.yaml`). Nada de `data/` se sube a git.
- Toda gráfica de ajuste lleva el panel de pulls. Toda gráfica hecha con datos sintéticos lleva la etiqueta *Simulación sintética*.
- Toda función usada en dos notebooks se mueve a `src/hepss/`. Este mes: `hepss.io.guardar_candidatos`, `hepss.io.leer_candidatos` y `hepss.ajustes.grafica_ajuste` (esqueletos con su especificación).

## Datos

- Los notebooks del mes 2 leen `data/candidatos_dimuon.root`, que escribe el notebook 04 (E5.1) a partir del archivo DoubleMuParked 2012 del mes 1 con tus funciones `leer_muones` y `cuadrivectores`. Si esas funciones no están terminadas, termínalas primero.
- Sin red, el respaldo sintético del mes 1 funciona igual (`HEPSS_SINTETICO=1`). Los datos sintéticos no tienen radiación de estado final (FSR), así que la cola izquierda del J/ψ es más corta que con datos reales.
- Librerías nuevas: `iminuit`, `scipy` y `zfit` (ya están en `environment.yml` y `requirements.txt`; la primera celda de cada notebook las instala en Colab). zfit usa TensorFlow: la primera vez tarda en importar.

## Semana 5: verosimilitud vs χ²

El entregable es `04_chi2_vs_nll.ipynb`: el pico del J/ψ ajustado con χ² sobre histogramas y con máxima verosimilitud sin binear, y una gráfica de cómo cambia el número de eventos de señal con el número de bins.

Lecturas: revisión de *Statistics* del [PDG](https://pdg.lbl.gov) (secciones de máxima verosimilitud y mínimos cuadrados); G. Cowan, *Statistical Data Analysis*, capítulos 6 y 7; documentación de `iminuit.cost`.

| Ejercicio | Qué hacer | Verificación |
| --- | --- | --- |
| E5.1 | Seleccionar pares μ⁺μ⁻ (exactamente 2 muones de carga opuesta) en 2 M eventos y guardar los de 2.6 < mμμ < 4.2 GeV en `data/candidatos_dimuon.root`: `TTree` `Candidatos` con branches `masa`, `pt`, `pt1`, `eta1`, `pt2`, `eta2`, y el origen de los datos | Es un `TTree` con esas branches, más de 20 000 candidatos y el máximo en el J/ψ |
| E5.2 | Implementar `hepss.io.guardar_candidatos` y `hepss.io.leer_candidatos` | Ida y vuelta de un archivo de prueba; lectura con rango de masa |
| E5.3 | Escribir la pdf Gauss + exponencial normalizada en la ventana 2.95–3.25 GeV y su acumulada extendida | La integral en la ventana es 1 para varios valores de los parámetros |
| E5.4 | Ajuste extendido sin binear (`ExtendedUnbinnedNLL`) de 2000 candidatos con iminuit; HESSE y MINOS; perfil de la verosimilitud en la masa | Ajuste válido, ns + nb = N, mu a menos de 10 MeV de la masa del J/ψ, MINOS ≈ HESSE |
| E5.5 | Ajustar con χ² de Neyman y con verosimilitud binneada para 10 a 400 bins; tabla y gráfica de ns contra número de bins | La verosimilitud binneada coincide con la sin binear; el χ² con 200 bins subestima ns en más de 2σ |

Preguntas para la bitácora: ¿por qué el intervalo de 1σ es Δ(−2 ln L) = 1? ¿Por qué el χ² de Neyman subestima la señal con pocos eventos por bin y qué pasa con los bins vacíos?

## Semana 6: modelos de señal y fondo en zfit

El entregable es `05_zfit_extendido.ipynb`: ajuste extendido de todos los candidatos del J/ψ con cuatro modelos, cada uno con su gráfica de pulls, la tabla de comparación y el modelo nominal guardado.

Lecturas: tutoriales de [zfit](https://zfit.readthedocs.io) (*Introduction*, *Extended fits*, *Composite models*); definición de la función Crystal Ball (por ejemplo en la documentación de zfit) y por qué se usa para picos con radiación.

| Ejercicio | Qué hacer | Verificación |
| --- | --- | --- |
| E6.1 | Leer los candidatos con `leer_candidatos` y crear `zfit.Space` y `zfit.Data` | El número de eventos en zfit coincide con el del `TTree` |
| E6.2 | Ajuste extendido Gauss + exponencial con `ExtendedUnbinnedNLL` y errores de Hesse | Ajuste válido; Ns + Nb = N |
| E6.3 | Implementar `hepss.ajustes.grafica_ajuste`: datos, modelo, componentes y panel de pulls | Devuelve un pull por bin y guarda la figura |
| E6.4 | Ajustar Crystal Ball + exponencial, doble CB + exponencial y doble CB + Chebyshev (n de las colas fijos en 10); tabla con Ns, χ²/ndf de los pulls y ΔNLL | Todos válidos; la doble CB describe mejor el pico que la Gaussiana |
| E6.5 | Ajustar Gauss + exponencial por separado con los dos muones en el barril (\|η\| < 0.9) y en los endcaps (\|η\| > 1.2) | La anchura en los endcaps es mayor que en el barril |
| E6.6 | Comparar Ns entre modelos: forma del fondo (exponencial vs Chebyshev) y colas de la señal (CB vs doble CB), contra el error estadístico | Explicas cuáles diferencias cuentan como sistemática y por qué |
| E6.7 | Guardar los parámetros del modelo nominal en `data/ajuste_jpsi.yaml` | El YAML tiene valores y errores de todos los parámetros |

Preguntas para la bitácora: ¿qué patrón de pulls deja un modelo de señal demasiado estrecho en las colas? ¿Por qué la suma de los candidatos de todo el detector no es una Gaussiana?

## Semana 7: validación con toys

El entregable es `06_toys.ipynb`: 500 toys del modelo nominal, el `TTree` de resultados `data/toys_jpsi.root` y la distribución de pulls de los yields con media y anchura ± error.

Lecturas: sección de toys de los tutoriales de zfit (`create_sampler`, `resample`); concepto de cobertura en la revisión de *Statistics* del PDG.

| Ejercicio | Qué hacer | Verificación |
| --- | --- | --- |
| E7.1 | Construir el modelo de referencia (doble CB con colas fijas del YAML + exponencial) y ajustarlo a 10 000 candidatos | Ajuste válido; flotan solo mu, sigma, lam, Ns y Nb |
| E7.2 | Generar y reajustar 500 toys extendidos, regresando los parámetros a su valor verdadero antes de cada toy; guardar los resultados en un `TTree` | 500 entradas; al menos 98 % de ajustes válidos |
| E7.3 | Pulls de Ns y ajuste gaussiano sin binear de su distribución | Media compatible con 0 y anchura compatible con 1 (verificación a 3σ; se discute a 1–2σ) |
| E7.4 | Pulls de Nb, mu y sigma; cobertura de Ns | La cobertura de ±1σ es compatible con 68 % |
| E7.5 | (Opcional) Toys generados con la doble CB y ajustados con una Gaussiana | Explicas el sesgo y lo relacionas con E6.6 |

**Criterio de éxito (punto de control de la semana 8):** media de los pulls compatible con 0 y anchura compatible con 1, ambas dentro de su incertidumbre estadística (1/√N_toys para la media y aproximadamente 1/√(2 N_toys) para la anchura).

## Semana 8: canal de control del grupo

Si ya tienes la cuenta de cómputo y el acceso al repositorio del grupo: correr el framework de ajuste del grupo sobre Bs → J/ψ φ, con restricciones gaussianas sobre los parámetros de las colas (el supervisor da las instrucciones). Si todavía no, se hace el respaldo con el pico ψ(2S) de Open Data en `06b_psi2s_restricciones.ipynb`:

| Ejercicio | Qué hacer | Verificación |
| --- | --- | --- |
| E8.1 | Ajuste doble CB + exponencial del ψ(2S) (3.45 a 3.95 GeV) con las colas libres | Ajuste válido |
| E8.2 | Mismo ajuste con restricción gaussiana de `alphaL` y `alphaR` a los valores del J/ψ | El error de Ns no crece; los pulls de la restricción están dentro de ±3 |
| E8.3 | Cociente de yields ψ(2S)/J/ψ con su error y cociente de anchuras | El cociente de anchuras es parecido al cociente de masas; explicas por qué |

Presentación de 10 min: selección y `TTree`, modelo nominal y alternativas con pulls, resolución por región de η, toys y, si aplica, el ajuste restringido.

## Punto de control y preguntas del mes

Pasas al mes 3 si el ajuste extendido de la semana 6 es válido con pulls razonables, los pulls de los toys de la semana 7 cumplen el criterio y respondes bien al menos 6 de estas 8 preguntas en la reunión de la semana 8. Si no, se toma una semana de refuerzo.

1. ¿Qué diferencia hay entre un ajuste de χ² y uno de máxima verosimilitud, y cuándo dan lo mismo?
2. ¿Qué añade el término extendido a la verosimilitud y por qué hace falta para medir un número de eventos?
3. ¿Por qué Δ(−2 ln L) = 1 da el intervalo de 1σ? ¿Cuándo difieren MINOS y HESSE?
4. ¿Qué es un pull y qué indica una media distinta de 0? ¿Y una anchura distinta de 1?
5. ¿Qué prueban los toys y qué no prueban?
6. ¿Por qué el pico del J/ψ tiene cola a la izquierda con datos reales?
7. ¿Por qué la resolución en masa es distinta en el barril y en los endcaps, y por qué crece con la masa de la resonancia?
8. ¿Qué es una restricción gaussiana y de dónde sale su anchura?
