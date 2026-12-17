# Cómo leer el código de análisis del grupo

En los notebooks haces las cosas paso a paso. Cuando entres al análisis del grupo (Bs → μ⁺μ⁻φ, con J/ψφ y ψ(2S)φ como control channels) vas a encontrar el mismo flujo, pero repartido en macros y scripts. Esta guía explica cómo está organizado ese código para que lo reconozcas rápido. Los fragmentos de código de aquí son ilustrativos: el código real, las rutas y las ntuplas están en el repositorio del grupo y te los da el supervisor.

| Paso en el grupo | Herramienta | Dónde lo practicas |
|---|---|---|
| 1. Ntupla completa → ntupla *slim* con las variables del análisis | `ROOT::RDataFrame` (macro de C++) | `03_seleccion.ipynb` (cuts, cutflow, `TTree`) |
| 2. Selección final (mass window, vetos de resonancias, matching en MC) | pandas, máscaras booleanas | `03_seleccion.ipynb` (E4.2, E4.6) |
| 3. Fit de la invariant mass del Bs, por bin de q² | zfit | `05_zfit_extendido.ipynb`, `06_toys.ipynb`, `06b_psi2s_restricciones.ipynb` |

## 1. Ntuplas slim con RDataFrame

La macro de C++ lee las ntuplas del CMSSW con un `TChain` y construye el dataset con tres operaciones de `RDataFrame`:

- **`Define`**: crea una columna nueva a partir de otras, con una expresión en texto (`"B_DecayVtxX - priVtxX"`) o con una función de C++ (cuadrivectores, ΔR, ángulos, ct). Es lo que en los notebooks haces con awkward y `vector`.
- **`Filter`**: aplica un cut. Cada filtro lleva un nombre, y `Report()` imprime el cutflow, igual que tu tabla de cuts del notebook 03.
- **`Snapshot`**: escribe un `TTree` nuevo solo con las branches que se listan. De ahí salen las ntuplas que luego se leen con `uproot` en Python.

`ROOT::EnableImplicitMT(n)` paraleliza el loop sobre eventos. Todo es *lazy*: nada se calcula hasta que se pide un resultado (`Count`, `Snapshot`, un histograma).

Cuts típicos de la preselección y su porqué:

| Cut | Para qué sirve |
|---|---|
| Trigger de doble muon *displaced* | El evento tiene que haber pasado el trigger con el que se mide |
| pT(μ) ≥ 4 GeV, \|η(μ)\| ≤ 2.4, muon ID *medium* | Muones bien reconstruidos dentro de la acceptance de las muon chambers |
| Kaones de carga opuesta, pT(K) > 0.95 GeV | El φ → K⁺K⁻ es neutro |
| \|m(KK) − m(φ)\| < 20 MeV | Mass window del φ |
| Probabilidad del vertex fit del J/ψ y del B > 1 % | Quita combinaciones que no vienen de un vertex común |
| ct > 0 | El Bs vuela antes de decaer (flight distance ~1 mm, ver E1.5) |
| ΔR(μ, K) > 0.01 | Que una misma traza no se use a la vez como muon y como kaon |

Variables derivadas que vas a ver mucho:

- **Lxy** y su significancia **Lxy/σ(Lxy)** (`sigLxyB`): distancia transversal entre el primary vertex y el vertex del B, dividida entre su error. El error se propaga con las matrices de covarianza de los dos vertices.
- **cos α** (`cosalfaB`): coseno del ángulo entre el momento del B y la dirección PV → SV. Para signal real es ≈ 1.
- **ct** (`Bdl`, `BdlE`): proper decay length, ct = Lxy · m / pT, con su error.
- **q² = m(μμ)²**: el análisis se hace en bins de q².
- **Ángulos** cos θ_l, cos θ_K y φ: se calculan con boosts al sistema en reposo del dimuon, del par KK y del Bs.

## 2. Selección final en pandas

Con la ntupla slim en un `DataFrame`, cada cut es una máscara booleana y la selección es el AND de todas:

```python
b_window = (df["massB"] > 5.1) & (df["massB"] < 5.7)     # mass window del Bs
fuera_jpsi = (df["massJ"] < 2.980) | (df["massJ"] > 3.210)  # veto del J/ψ
seleccion = b_window & fuera_jpsi
df_sel = df[seleccion]
```

Los paréntesis alrededor de cada comparación son obligatorios: en Python `&` y `|` tienen más precedencia que `<` y `>`.

La misma función de selección sirve para tres regiones de m(μμ):

- **nonResonant**: se quitan las ventanas del J/ψ y del ψ(2S) (vetos). Es el signal raro Bs → μ⁺μ⁻φ.
- **ResonantJpsi**: solo la ventana del J/ψ. Es el control channel Bs → J/ψφ.
- **ResonantPsi**: solo la ventana del ψ(2S).

### Cuts anti-radiación

Un J/ψ → μ⁺μ⁻ que pierde energía por final state radiation, o que se reconstruye mal, da una m(μμ) más baja y una m(B) más baja **en la misma cantidad**. Esos eventos se salen de la ventana del J/ψ y contaminan la región nonResonant, sobre la diagonal m(B) − m(Bs) ≈ m(μμ) − m(J/ψ). El cut anti-radiación quita esa banda:

```python
d = (df["massB"] - M_BS) - (df["massJ"] - M_JPSI)
anti_rad = (np.abs(d) > 0.145) | (df["massJ"] > M_JPSI)
```

Lo mismo se hace para el ψ(2S).

### Matching en MC

En el MC sabemos qué partículas se generaron (truth information). **Matching** quiere decir comprobar que cada partícula reconstruida que forma el candidato corresponde a la partícula generada del decay de signal. Se mide con la distancia angular

ΔR = √(Δη² + Δφ²),  con Δφ llevado al intervalo [−π, π],

entre la traza reconstruida y la partícula generada. Un candidato está *matched* si ΔR es pequeño para los cuatro productos: en el grupo, ΔR < 0.004 para los muones y ΔR < 0.03 para los kaones. El cut es más estricto para los muones porque su dirección se mide mejor.

¿Para qué sirve? En un evento de MC de signal también se forman candidatos falsos: un kaon de otro lado del evento, un muon intercambiado, etc. Si no se pide matching, el "signal" del MC trae background combinatorio y las shapes y efficiencies que se sacan de él salen mal. Por eso el matching solo se aplica al MC (`isMC=True`): en datos no hay truth information.

```python
def delta_r(eta1, phi1, eta2, phi2):
    dphi = (phi1 - phi2 + np.pi) % (2 * np.pi) - np.pi  # Δφ en [−π, π]
    return np.hypot(eta1 - eta2, dphi)
```

En el notebook 03 haces lo mismo con NanoAOD en E4.6, usando el índice `Muon_genPartIdx`, que ya trae el matching hecho.

### Corrección de la masa con la masa del dimuon

En los canales resonantes se usa m(B)′ = m(μμKK) − m(μμ) + m_PDG(J/ψ). Así se quita la resolution del dimuon de la masa del B y el peak queda más estrecho. En el canal nonResonant no se puede, porque el dimuon no viene de una resonancia de masa conocida.

## 3. Fit de masa con zfit

El script de fit del grupo sigue la misma estructura que tu notebook 05:

```python
obs = zfit.Space("massB", (5.1, 5.7))                     # observable y rango
signal = modelos.doble_cb_mas_gauss(obs, ...)             # DCB + Gauss para el signal
background = modelos.exponencial(obs, ...)                # exponencial para el background
datos = zfit.Data.from_numpy(obs, df_sel["massB"].to_numpy())
nll = zfit.loss.UnbinnedNLL(signal, datos)                # MC: solo signal, sin extended
resultado = zfit.minimize.Minuit().minimize(nll)
resultado.hesse()                                         # errores
```

- Los modelos viven en un módulo aparte (como tu `hepss.ajustes`) y cada parámetro se da como `[valor inicial, mínimo, máximo]`.
- El fit se repite **por bin de q²**. Los bins de las resonancias se tratan aparte.
- En **MC** se ajusta solo el signal con un `UnbinnedNLL` para fijar la shape (tails de la DCB, widths). En **datos** se usa signal + background con un `ExtendedUnbinnedNLL`, con los parámetros de los tails fijos o con Gaussian constraints a los valores del MC. Es justo lo que practicas en `06b_psi2s_restricciones.ipynb`.
- Los resultados se guardan en JSON (tú usas YAML: misma idea) y cada fit produce una gráfica con panel de pulls, en escala lineal y log.

## 4. Nombres de branches en las ntuplas del grupo

| Branch | Qué es |
|---|---|
| `massB`, `massJ`, `massphi` | Invariant mass del Bs, del dimuon y del par KK |
| `q2` | m(μμ)² |
| `Bpt`, `Beta`, `Jpsipt`, `mu1pt`, `K1pt`, ... | pT y η de cada objeto |
| `Bdl`, `BdlE` | ct del Bs y su error |
| `sigLxyB`, `cosalfaB` | Significancia de Lxy y cos α |
| `Bprob`, `Jprob` | Probabilidad del vertex fit |
| `costhetal`, `costhetak`, `phi` | Ángulos del decay |
| `drmu1`, `drmu2`, `drpi1`, `drpi2` | ΔR reco–gen para el matching (solo MC; `pi` son los kaones) |
| `...Gen` | Variables a nivel generador (solo MC) |

## Preguntas para la bitácora

1. ¿Por qué el matching se pide en MC y no en datos? ¿Qué le pasaría a la shape del signal si se quita?
2. Dibuja (a mano basta) el plano m(μμ) vs m(B) y marca dónde caen los eventos J/ψ con radiation. ¿Por qué un cut en m(μμ) solo no basta para quitarlos?
3. ¿Por qué se ajusta primero el MC y luego los datos con los tails fijos o con constraints?
