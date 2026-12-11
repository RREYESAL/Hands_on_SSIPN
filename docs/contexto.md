
# Contexto físico del mesón $B_s^0$

## Naturaleza y propiedades

La partícula $B_s^0$ es un hadrón que forma parte de la familia 
de los mesones. Los mesones convencionales están compuestos 
por un quark y un antiquark de valencia. En particular, 
este mesón se compone de un quark strange ($s$) y un 
antiquark bottom ($\bar{b}$), ligados mediante la interacción 
fuerte.

Las propiedades del mesón $B_s^0$, de acuerdo con la ficha 
del Particle Data Group (PDG) 2026, son:

- Masa: $(5366.93 \pm 0.10)\ \mathrm{MeV}/c^2$.
- Vida media: $(1.515 \pm 0.006)\ \mathrm{ps}$.
- Longitud característica: $c\tau=454.2\ \mu\mathrm{m}$.
- Carga eléctrica: $Q=0$.

## Canales de decaimiento

### Canal $B_s^0 \rightarrow J/\psi\,\phi$

Este canal tiene una fracción de ramificación de

$$
\mathcal{B}=(1.01\pm0.04)\times10^{-3}.
$$

Experimentalmente se estudia el estado final

$$
B_s^0\rightarrow J/\psi\,\phi
\rightarrow\mu^+\mu^-K^+K^-.
$$

Este canal permite estudiar las oscilaciones entre el 
mesón y su antipartícula y contrastar las predicciones del Modelo 
Estándar.

### Canal $B_s^0\rightarrow\mu^+\mu^-$

Este canal tiene una fracción de ramificación de

$$
\mathcal{B}=(3.34\pm0.27)\times10^{-9}.
$$

Su estudio permite comprobar las predicciones del
modelo y buscar posibles indicios de nueva física.

## Reconstrucción del $J/\psi$

Se utiliza el decaimiento $J/\psi\rightarrow\mu^+\mu^-$ 
debido a que los muones son partículas relativamente 
penetrantes y pueden identificarse con buena precisión 
en el detector CMS.

Mediante la conservación del cuadrimomento es posible 
reconstruir la masa invariante del $J/\psi$ a partir de 
las energías y momentos de los dos muones.

## Referencias

- [PDG 2026 — Bottom, Strange Mesons (pp. 140-146)](https://pdg.lbl.gov/2026/tables/rpp2026-sum-mesons.pdf)


## Cadena detector → notebook

| Paso | Qué hace | Qué se pierde o se gana |
| --- | --- | --- |
| Detector | Registra las señales producidas por las partículas al interactuar con sus distintos subsistemas. | Se ganan mediciones experimentales, pero no se detectan todas las partículas ni se conocen sus propiedades con exactitud. |
| Trigger (L1 y HLT) | Selecciona eventos de interés mediante electrónica especializada y algoritmos computacionales. | Se reduce la cantidad de datos, pero se pierden los eventos rechazados y pueden introducirse sesgos. |
| Reconstrucción offline | Combina las señales del detector para identificar candidatos a partículas y reconstruir sus propiedades físicas. | Se ganan trayectorias, momentos, cargas y vértices, sujetos a incertidumbres experimentales. |
| NanoAOD | Almacena las variables físicas reconstruidas en un formato compacto de archivos ROOT. | Se gana eficiencia de almacenamiento y procesamiento, pero se pierden detalles de bajo nivel del detector. |
| Notebook | Procesa los datos mediante Python para seleccionar eventos, calcular observables y realizar análisis estadísticos. | Se ganan resultados físicos interpretables, pero al seleccionar o agrupar datos se reduce la información individual utilizada. |

