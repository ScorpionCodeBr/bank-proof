# BankProof

**Consistencia diaria, pública y mecánicamente verificable de las cifras reportadas de un banco, con compromiso criptográfico para los pasivos.**

> BankProof prueba solo que las cifras que un banco eligió reportar satisfacen las reglas que eligió declarar, en un instante declarado: de los diez invariantes, solo el Invariante 8 — el compromiso de suma de Merkle — vincula a un reportante adverso, y solo sobre la lista de pasivos que entregó; los Invariantes 1–7 reverifican la aritmética del propio reportante; el lado de los activos es atestación por firmantes nombrados, no es una prueba; y un banco que mienta en la entrada, omita cuentas que nadie verifica, o reescriba un historial que nadie archivó aún puede publicar un PASS.

Los bancos afirman su solvencia en un PDF, meses después, a puerta
cerrada. BankProof convierte esa afirmación en una prueba que
cualquiera puede volver a ejecutar — en público, a diario, a partir
de las mismas cifras reportadas.

> La reserva fraccionaria es lícita en todos los países del mundo.
> Aun así, los bancos han quebrado — y han cometido fraude contable —
> a lo largo de la historia económica. El problema no es la reserva
> fraccionaria en sí. El problema es que la solvencia se afirma en un
> PDF, meses después, y la verifican unas pocas personas a puerta
> cerrada.
>
> Bitcoin resolvió una versión más estrecha de este problema en
> público: es seudónimo, pero cualquiera puede verificar el total
> emitido, la emisión máxima y cada movimiento. BankProof hace la
> misma pregunta para los bancos: **¿puede un banco probar, a diario
> y en público, que sus cifras cuadran?**

BankProof es un proyecto abierto y público para construir software que:

1. **Formaliza** los invariantes contables de un banco como
   afirmaciones verificables por máquina, no como prosa.
2. **Verifica** a diario los requisitos de capital, liquidez y
   apalancamiento de Basilea III / IV, a partir de los mismos datos,
   en público.
3. **Publica** valores agregados, con preservación de la privacidad,
   a diario — para accionistas, depositantes y supervisores — sin
   publicar los datos de ningún depositante individual.
4. **Permite que usted vuelva a ejecutar la prueba** — auditores,
   contadores, matemáticos, reguladores, periodistas, depositantes.

Este repositorio es el punto de partida: la visión, el modelo formal,
el mapa de Basilea, el modelo de amenazas y un prototipo funcional.
No es un banco, no es un regulador, no es una garantía y no es una
promesa de que algún banco sea solvente. Es una herramienta para
hacer verificable esa afirmación.

Idiomas: [English](README.md) · [Português (Brasil)](README.pt-BR.md) ·
[Español](README.es.md) · [Français](README.fr.md)

La documentación técnica completa está en inglés en los archivos de
`docs/` — el inglés es el texto canónico y prevalece en caso de
conflicto. Las traducciones son bienvenidas (vea
[CONTRIBUTING.md](CONTRIBUTING.md) y
[docs/23-multilingual-docs.md](docs/23-multilingual-docs.md)).

## La idea central, en un párrafo

El balance de un banco debe satisfacer siempre
`Activos = Pasivos + Patrimonio`. El capital no es una impresión —
es una razón: el capital principal (CET1) sobre los activos
ponderados por riesgo, con pisos fijados por Basilea. La liquidez
tampoco es una impresión: la razón de cobertura de liquidez (LCR) y
la razón de financiación estable neta (NSFR) son aritmética. Si esas
afirmaciones se escriben como invariantes formales, se alimentan con
datos atestados y con marca de tiempo, y se publican con compromisos
criptográficos (árboles de suma de Merkle para los pasivos,
atestaciones firmadas para los activos), la solvencia deja de ser
una afirmación y se convierte en una prueba que cualquiera puede
verificar — y la falta de prueba se hace visible de inmediato, no en
el próximo informe trimestral.

## Quién lee la prueba — un objeto, cuatro públicos

El mismo objeto de prueba diario sirve a cuatro públicos, cada uno
leyendo de él lo que su decisión necesita, y ninguno recibiendo
datos individuales de cuentas ni una posición en tiempo real — la
afirmación es una prueba diaria verificada, no un flujo en vivo:

| Público | Recibe | No recibe |
|---|---|---|
| Mercado (depositantes, accionistas, periodistas, público) | Objeto de prueba completo + veredicto por invariante, a diario | Saldos individuales; un juicio sobre si el banco *va* a quebrar |
| Banco central (autoridad monetaria + supervisor) | El mismo objeto público + una serie agregada verificable de la base de depósitos sobre la que se levanta el encaje; una alarma pública cuando un banco deja de probar | Datos confidenciales de supervisión; ningún poder de fijar la tasa del encaje a partir de la prueba (la prueba verifica la *base*, no la *tasa*) |
| Fondo de garantía de depósitos | Totales verificables de depósitos cubiertos por institución + alerta (AUSENTE/FALLO) + pruebas de inclusión por acreedor en la resolución | Identidades y saldos de depositantes en masa; prueba de la solvencia del propio fondo; una lista lista de acreedores (eso es del liquidador) |
| Aseguradoras / reaseguradoras de bancos | Objeto de prueba + serie histórica verificable por banco y por sistema, para la suscripción de riesgos | Detalle de la cartera de crédito; un pronóstico de quiebra; una calificación — BankProof es un insumo de suscripción, no un sustituto de ella |

Las aseguradoras y reaseguradoras son adoptantes prospectivos, no
requisitos validados: ninguna aseguradora fue consultada en la
preparación de este diseño. Vea
[docs/15-adoption-path.md](docs/15-adoption-path.md).

## Qué es BankProof — y qué no es

| Es | No es |
|---|---|
| Una especificación pública + implementación de referencia | Un banco, una CBDC o una moneda nueva |
| Un sistema de prueba para cifras *reportadas* | Una garantía de que las cifras reportadas son verdaderas |
| Agregación con preservación de la privacidad (ningún depositante individual publicado) | Una filtración de datos de clientes |
| Compatible con la reserva fraccionaria | Una propuesta de abolir la reserva fraccionaria |
| Una herramienta para auditores, supervisores y el público | Un sustituto de auditores o supervisores |

El límite honesto importa: el software puede probar que los activos,
pasivos y ponderaciones de riesgo *reportados* satisfacen las
reglas. No puede probar que un banco no mintió en la puerta de
entrada de los datos. Por eso el diseño combina verificación formal
con atestación independiente, muestreo, reconciliación contra
sistemas de pago y responsabilidad legal por atestación falsa. Vea
[docs/07-threat-model-and-limits.md](docs/07-threat-model-and-limits.md).

## Estado actual

- **v0.2** — verificador Python endurecido de los invariantes 1–10
  (aritmética exacta con `Decimal`, vectores dorados, pruebas de
  propiedad) y una segunda implementación en JavaScript sin
  dependencias (`impl-js/`), que reverifica los mismos objetos de
  prueba con los mismos hashes y veredictos. Los portes Go y C del núcleo de codificación
  canónica coinciden con Python y JavaScript.
- **v0.3** — piloto **emulado**: publicación diaria firmada y
  encadenada sobre cuentas sintéticas, reconciliación contra
  liquidación emulada y participación emulada en los agregados
  monetarios, auditor emulado y flujo emulado de prueba de inclusión
  del depositante (docs/19). Una institución real, datos reales y
  depositantes reales son límites de despliegue, no trabas del diseño.
- **v1.0 (cerrado el 2026-12-15; ver CHANGELOG.md)** — formato del objeto de prueba v1 congelado
  (`spec/FORMAT-V1.md`); informe al supervisor en forma emulada
  (docs/20); panel de comparación entre bancos en forma emulada, sin
  clasificación (docs/21); proxy diario verificable de M1 en forma
  emulada, con cobertura explícita (docs/22); documentación
  multilingüe (este archivo y sus hermanos PT-BR/FR, docs/23);
  paquete de compromiso formal preparado y no enviado (docs/24);
  CLI de verificación para extraños y kit de conformidad
  (docs/25). La aceptación por instituciones reales y por un supervisor real es un
  límite de despliegue, no algo que este repositorio pueda probar.

Nada aquí es software de producción y nada aquí debe usarse para
juzgar a un banco real. Todos los ejemplos son sintéticos; no se
incluye ningún dato real de banco ni de cliente. La hoja de ruta
completa está en [ROADMAP.md](ROADMAP.md).

## Cómo ejecutar y verificar

Menos de 5 minutos, sin cuentas, sin datos reales de banco — todo es
sintético. Necesita Python 3.10+.

```bash
git clone https://github.com/ScorpionCodeBr/bank-proof.git
cd bank-proof
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[test]"
python -m bankproof.demo
python -m bankproof verify spec/proof-object.example.json
python -m pytest tests/ -q
```

La demo es el primer resultado (segundos). El comando `verify` sobre
el ejemplo incluido debe imprimir **INCOMPLETE** y salir con código
1: no es un fallo de instalación; el ejemplo no lleva firma del
banco, recibo de archivista ni ancla, y su raíz no puede
recalcularse sin la lista de hojas, así que un verificador honesto
no puede llamarlo PASS. La suite completa tarda unos minutos.

Suite de pruebas: 264 pruebas superadas (`python -m pytest tests/ -q`).
La demo sintética calcula razones de capital, apalancamiento, LCR y
NSFR, construye el árbol de suma de Merkle sobre los pasivos y emite
una prueba de inclusión para una cuenta seudonimizada — probando el
total sin revelar las demás.

## Licencia — la más abierta posible

Licencia MIT para el código — vea [LICENSE](LICENSE). Úselo, cópielo,
modifíquelo, véndalo, construya un negocio sobre él. La única
condición es mantener el aviso de la licencia. La documentación de
este repositorio se libera bajo CC0 (dominio público), salvo
indicación contraria en un archivo, para que la especificación en sí
nunca pueda quedar encerrada.
