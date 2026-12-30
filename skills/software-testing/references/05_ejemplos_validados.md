# Ejemplos resueltos y validados de técnicas de testing

**Identificador:** DOC-05 · **Versión:** 1.0 · **Fecha:** 2026-12-27  
**Alcance:** ejemplos originales, sintéticos y tecnológicamente agnósticos; nivel avanzado.  
**Fundamento:** fuentes S02–S04, S14–S22, S26–S29 de [DOC-00](00_indice_fuentes.md); técnicas en DOC-01, selección en DOC-02, métricas en DOC-03 y formatos en DOC-04.

**Estado de validación:** las reglas y salidas esperadas son especificaciones didácticas expresamente definidas. Se han contrastado los conjuntos de cobertura enumerables, las combinaciones, pares de MC/DC y operaciones aritméticas mediante comprobaciones programáticas independientes de una implementación productiva. Los resultados de ejecución de servicios, sistemas, modelos y experimentos son ejemplos hipotéticos o diseños no ejecutados, no evidencia empírica. Los casos con resultado esperado no acreditan que una aplicación real pase la prueba.

## Índice rápido

- E01 — Particiones de equivalencia y análisis de valores límite
- E02 — Tabla de decisión con reglas agregadas y precedencia
- E03 — Estados, transiciones válidas, inválidas y secuencias
- E04 — Pairwise sin restricciones y con restricciones verificadas
- E05 — Decisiones, condiciones y MC/DC
- E06 — Mutación: calidad de aserciones y cálculo transparente
- E07 — Oráculo parcial: propiedades, metamorfismo y testing diferencial
- E08 — Contratos, integración e idempotencia
- E09 — Concurrencia, inyección de fallos y recuperación controlada
- E10 — Percentiles, throughput y criterios de rendimiento
- E11 — Reconciliación de datos: un total correcto puede ocultar defectos
- E12 — IA: clasificación, segmentos y acciones de agentes
- E13 — Progreso, pass rate, cobertura y riesgo residual
- E14 — Cero fallos, tamaño muestral e intervalo de confianza
- E15 — Caso integrador: seleccionar y combinar técnicas, medir y decidir
- 16. Mapa de validación y uso didáctico

## E01 — Particiones de equivalencia y análisis de valores límite

**Selección:** D01 → T-BB01, T-BB02; M03/M04; P08. Base S02/S03.

### Especificación original

Una solicitud declara una edad en años enteros. Aceptar si 18 ≤ edad ≤ 65. Rechazar si el entero está fuera del rango. Si falta, es nulo, no es un número entero tipado o no es un valor admitido por el contrato, devolver error de formato sin evaluar elegibilidad. Se adopta validación estricta: la cadena "18" no se coerciona.

Modelo de particiones para enteros: EP1={x<18}, EP2={18≤x≤65}, EP3={x>65}. EP4=nulo, EP5=no entero numérico, EP6=cadena no admitida (incluye texto), EP7=campo ausente. El modelo agrupa otras entradas de tipo no admitido en una partición adicional si el contrato las permite recibir; aquí se limita el dominio de formatos a los siete grupos definidos (no incluye objetos, listas ni booleanos). Los tipos inválidos y ausencias se prueban separadamente; no son valores límite del dominio entero.

| TC | Entrada | Partición | Oráculo |
|---|---|---|---|
| TC-E01-01 | 17 | EP1 | Rechazo de elegibilidad |
| TC-E01-02 | 18 | EP2 | Aceptación |
| TC-E01-03 | 65 | EP2 | Aceptación |
| TC-E01-04 | 66 | EP3 | Rechazo de elegibilidad |
| TC-E01-05 | null | EP4 | Error de formato |
| TC-E01-06 | 18.5 | EP5 | Error de formato |
| TC-E01-07 | "18" | EP6 | Error de formato |
| TC-E01-08 | ausente | EP7 | Error de formato |

- M03 diseñadas: 7/7 = 100% en el modelo; una válida y seis inválidas si la clasificación es elegibilidad/entrada aceptada según reglas anteriores.
- Para 2-value sobre cortes 17↔18 y 65↔66, conjunto B2={17,18,65,66}, diseño 4/4.
- Para una variante de análisis de los dos extremos válidos como anclas y sus vecinos, B={17,18,19,64,65,66}. Añadir 19 y 64 para alcanzar 6/6 respecto de B.
- Para el criterio de tres valores por **cada uno de los valores de frontera adyacentes de ambas particiones** (17,18,65,66) siguiendo el tratamiento CTFL, B3={16,17,18,19,64,65,66,67}. Los cuatro adicionales sobre B2 son 16,19,64,67. Diseño de la suite inicial: 4/8=50% B3; suite ampliada: 8/8. Esperados: 16 y 67 rechazo; 19 y 64 aceptación.

No confundir las dos variantes, ni medir cobertura de ejecución con estos diseños. La granularidad 1 año es un supuesto del contrato; fechas, cálculo de edad real, tipos más amplios y otras reglas requieren nuevos modelos.

## E02 — Tabla de decisión con reglas agregadas y precedencia

**Selección:** D02 → T-BB03; M05; P08. Base S02/S03.

Un pedido tiene tres condiciones booleanas independientes: S=hay stock, A=dirección válida, P=pago autorizado. Una evaluación devuelve exactamente una respuesta con precedencia: si no S, "SIN_STOCK"; en otro caso si no A, "DIRECCIÓN_INVÁLIDA"; si no P, "PAGO_RECHAZADO"; en caso contrario, "ACEPTADO". Para este ejercicio se asume que las tres condiciones están disponibles y no se realizan efectos de cobro/reserva en la evaluación.

| Regla agregada | S | A | P | Esperado |
|---|---|---|---|---|
| R1 | F | - | - | SIN_STOCK |
| R2 | V | F | - | DIRECCIÓN_INVÁLIDA |
| R3 | V | V | F | PAGO_RECHAZADO |
| R4 | V | V | V | ACEPTADO |

El guion significa irrelevante para esa regla, no imposible. Las cuatro reglas son mutuamente excluyentes y exhaustivas para booleanos independientes.

| TC | S,A,P | Regla | Esperado |
|---|---|---|---|
| TC-E02-01 | F,F,F | R1 | SIN_STOCK |
| TC-E02-02 | V,F,F | R2 | DIRECCIÓN_INVÁLIDA |
| TC-E02-03 | V,V,F | R3 | PAGO_RECHAZADO |
| TC-E02-04 | V,V,V | R4 | ACEPTADO |

M05 de diseño de reglas agregadas = 4/4=100%. Combinaciones completas factibles = 2³=8; la suite muestra 4/8=50% de ellas. Para comprobar precedencia y valores irrelevantes, añadir (F,F,V), (F,V,F), (F,V,V) → SIN_STOCK y (V,F,V) → DIRECCIÓN_INVÁLIDA; así se alcanza 8/8 de combinaciones completas. Si pago no puede evaluarse sin dirección válida en un contrato real, revisar el modelo de factibilidad y la estrategia de oráculo.

El mismo modelo puede incorporar criterios de aceptación T-EX04 y escenarios T-BB06; otra obligación comprobaría que ninguno de los rechazos genera cargo, reserva o cambio improcedente, solo si el sistema realmente realiza esos efectos.

## E03 — Estados, transiciones válidas, inválidas y secuencias

**Selección:** D03 → T-BB04/T-AD03; M06; P08. Base S02/S03/S18.

Un recurso tiene tres estados LIBRE (L), RETENIDO (R), VENDIDO (V). Modelo original, eventos sin guardas adicionales:

| ID | Origen | Evento | Destino | Resultado |
|---|---|---|---|---|
| e1 | L | retener | R | Retención creada |
| e2 | R | confirmar | V | Venta confirmada |
| e3 | R | cancelar | L | Retención liberada |
| e4 | R | expirar | L | Retención liberada por vencimiento |
| e5 | V | reembolsar | L | Recurso liberado |

Las demás combinaciones estado/evento son inválidas: rechazo explícito, estado sin cambio y sin efecto de negocio adicional. Evento desconocido fuera del alfabeto constituye otra condición. Inicio L; cada caso restablece estado controladamente.

| TC | Secuencia de eventos | Estados esperados sucesivos | Transiciones diseñadas |
|---|---|---|---|
| TC-E03-01 | retener, cancelar | R,L | e1,e3 |
| TC-E03-02 | retener, expirar | R,L | e1,e4 |
| TC-E03-03 | retener, confirmar, reembolsar | R,V,L | e1,e2,e5 |
| TC-E03-04 | confirmar (desde L) | L, rechazo | Inv(L,confirmar) |
| TC-E03-05 | retener, confirmar, retener | R,V,V (última rechazada) | e1,e2, Inv(V,retener) |
| TC-E03-06 | retener, reembolsar | R,R (última rechazada) | e1, Inv(R,reembolsar) |

M06 diseñadas: estados 3/3, transiciones válidas 5/5. El alfabeto contiene 5 eventos; 3×5=15 pares estado/evento, 5 válidos y 10 inválidos en este modelo. Suite cubre 3/10=30% de las combinaciones inválidas. Los 7 restantes: L con cancelar/expirar/reembolsar; R con retener; V con confirmar/cancelar/expirar. No hay cobertura de todos los pares consecutivos válidos. El modelo se puede usar para MBT con criterio declarado; expiración temporal real requiere un reloj/control y límites de tiempo definidos.

## E04 — Pairwise sin restricciones y con restricciones verificadas

**Selección:** D04 → T-BB05; M07; P09. Base S14.

Tres parámetros A,B,C, cada uno en {0,1}. Sin restricciones hay 8 filas completas, y para fuerza t=2 se requieren 3 pares de parámetros × 4 combinaciones cada uno = 12 t-tuplas identificadas.

| TC | A | B | C |
|---|---:|---:|---:|
| TC-E04-01 | 0 | 0 | 0 |
| TC-E04-02 | 0 | 1 | 1 |
| TC-E04-03 | 1 | 0 | 1 |
| TC-E04-04 | 1 | 1 | 0 |

Verificación: AB={00,01,10,11}; AC={00,01,10,11}; BC={00,01,10,11}. M07=12/12=100%, con 4/8 configuraciones completas. No garantiza interacción ABC; por ejemplo, 111 no se ejecutaría.

**Restricción nueva:** no pueden coexistir A=1 y B=1. Universo completo factible =6 filas. AB permitido={00,01,10}; AC y BC mantienen 4 combinaciones, todas extendibles a filas válidas. Total 11 tuplas.

| TC | A | B | C |
|---|---:|---:|---:|
| TC-E04-11 | 0 | 0 | 0 |
| TC-E04-12 | 0 | 1 | 0 |
| TC-E04-13 | 0 | 1 | 1 |
| TC-E04-14 | 1 | 0 | 0 |
| TC-E04-15 | 1 | 0 | 1 |

M07=11/11=100%. La combinación completa 001 no se diseñó. Para cubrir B=1 con ambos valores C y A=1 con ambos C se requieren cuatro filas distintas; AB=00 exige una quinta, por lo que cinco es además mínimo en este modelo. Simplemente eliminar 110 de la suite inicial deja 3 filas válidas, que cubren 9/11 t-tuplas (81,82%), faltan AC=10 y BC=10. Debe regenerarse o repararse, no asumir que la restricción solo resta una obligación.

Cada caso real requiere semántica y resultado esperado para sus configuraciones; esta demostración verifica combinatoria del modelo, no comportamiento.

## E05 — Decisiones, condiciones y MC/DC

**Selección:** D06 → T-WB02–T-WB05; M09–M12; P08. Base S04.

Decisión booleana pura D=(A∧B)∨C. Se considera primero el **modelo proposicional**: A,B,C independientes y valores lógicos conocidos, sin efectos colaterales. V=verdadero, F=falso.

| TC | A | B | C | D esperado |
|---|---|---|---|---|
| TC-E05-01 | F | V | F | F |
| TC-E05-02 | V | F | F | F |
| TC-E05-03 | V | V | F | V |
| TC-E05-04 | V | F | V | V |

Pares unique-cause (cambia solo condición objetivo y cambia D):
- A: 01↔03, B=V, C=F.
- B: 02↔03, A=V, C=F.
- C: 02↔04, A=V, B=F.

Respecto del modelo: ambos resultados de D 2/2; todos los pares condición-valor 6/6; obligaciones de independencia 3/3; combinaciones completas 4/8=50%. El conjunto demuestra independencia lógica para esta variante y decisión. En código con cortocircuito, B puede no evaluarse si A=F, C puede no evaluarse si A∧B=V; verificar cómo el instrumento/criterio trata esos valores y qué evidencia admite. No declarar MC/DC de una implementación ni conformidad sectorial sin instrumentación y criterio aplicable.

## E06 — Mutación: calidad de aserciones y cálculo transparente

**Selección:** D09 → T-AD01; M14; P10. Base S16.

Especificación didáctica: precio final de 100 unidades al aplicar descuento del 10% si una condición de elegibilidad es cierta; si es falsa no se descuenta. Oráculo: exactamente 90 o 100 respectivamente, según regla. Un operador que cambia resta por suma produce 110 para elegible: la prueba de resultado exacto lo distinguiría, mientras una aserción “resultado >0” no.

Supongamos el siguiente **inventario sintético** para una suite y operadores elegidos:

| Estado | Cantidad |
|---|---:|
| Matados K | 6 |
| Sobrevivientes S | 1 |
| No cubiertos N | 1 |
| Equivalente demostrado E | 1 |
| No viable X | 1 |
| Inconcluso U | 0 |
| Total G | 10 |

M14: C=10-1-1-0=8; score determinado=6/8=75%. Si se ocultara el mutante no cubierto, 6/7≈85,71% describiría solo los ejercitados, no el score global definido. Si el no viable se reclasifica como inconcluso (X=0,U=1), C sigue en 8; score determinado 75%, conservador 6/9≈66,67%. Si hubiera un mutante presuntamente equivalente sin justificación, no se excluye por conveniencia.

Acción: analizar sobreviviente para fortalecer oráculo/datos; no cubierto para alcance estructural; revisar equivalencia y costes. Estos conteos son datos de ejemplo, no ejecución de un motor de mutación.

## E07 — Oráculo parcial: propiedades, metamorfismo y testing diferencial

**Selección:** D08 → T-AD02/T-AD04/T-AD06; M15; P10. Base S15/S17.

Contrato: ordenar ascendentemente una secuencia finita de enteros, preservando todos los valores y su multiplicidad. El procedimiento genera secuencias de tamaños acordados: vacía, unitaria, repetidos, signos, límites representables y orden inverso.

```text
P1(xs): cada par adyacente de ordenar(xs) está en orden no decreciente
P2(xs): multiconjunto(ordenar(xs)) = multiconjunto(xs)
P3(xs): ordenar(ordenar(xs)) = ordenar(xs)
MR1(xs, permutación): ordenar(permutar(xs)) = ordenar(xs)
MR2(xs, k): ordenar(map(x -> x+k, xs)) = map(x -> x+k, ordenar(xs))
            precondición: sin desbordamiento ni cambios de orden por representación
```

| Caso | Entrada/transformación | Salida o relación esperada |
|---|---|---|
| TC-E07-01 | [3,1,1] | [1,1,3], P1/P2/P3 |
| TC-E07-02 | permutación [1,3,1] | misma salida de origen [1,1,3], MR1 |
| TC-E07-03 | sumar 2 → [5,3,3] | [3,3,5], MR2 |
| TC-E07-04 | [] | [] |
| TC-E07-05 | candidato defectuoso [1,2,2] para [3,1,1] | P1 pasa y suma coincide (5), P2 falla: detecta alteración de multiplicidades |

P1 y P2 juntas caracterizan el resultado correcto para enteros con orden total, pero su comprobación sobre entradas finitas no prueba todas las entradas. P3/MR1/MR2 pueden descubrir discrepancias aunque no se conozca salida exacta para entradas grandes; no son completas aisladamente. Una implementación que devuelve [] siempre pasaría P1/P3/MR1/MR2, pero P2 falla con entrada no vacía.

Diferencial: comparar con un algoritmo independiente bajo el mismo contrato. Una discrepancia para [3,1,1] requiere adjudicación por el contrato/invariante, no por mayoría de implementaciones. Registrar seed, distribuciones, tamaño y contraejemplo en P10. No mide eficacia poblacional sin diseño estadístico.

## E08 — Contratos, integración e idempotencia

**Selección:** D05/D12 → T-AD11 + T-BB03/T-BB04; P03.

Contrato didáctico para una operación CrearOrden firmado por consumidores y proveedor:
- Solicitud válida con clave de idempotencia K y cuerpo P crea exactamente una orden; respuesta {id,estado=CREADA}.
- Repetición K, cuerpo idéntico dentro de una ventana especificada por contrato (adoptamos 10 minutos en el ejemplo), retorna el mismo ID/estado sin nuevo efecto.
- Reutilizar K con cuerpo diferente durante la ventana devuelve CONFLICTO sin cambiar orden.
- Campo requerido ausente devuelve VALIDACIÓN; ningún efecto persistente. El comportamiento después de la ventana requiere especificación aparte.

| TC | Precondición y acción | Esperado |
|---|---|---|
| TC-E08-01 | estado vacío; (K1,P1) válida | id X, CREADA; 1 orden persistida |
| TC-E08-02 | tras 01; repetir (K1,P1) a +1 min | mismo X; siguen 1 orden y mismo efecto de negocio |
| TC-E08-03 | tras 01; (K1,P2 distinto) a +2 min | CONFLICTO; ninguna nueva orden/cambio |
| TC-E08-04 | K2, falta campo requerido | VALIDACIÓN; no nueva orden |
| TC-E08-05 | dependencia confirma creación pero respuesta se pierde; retry misma K antes de 10 min | mismo X y un único efecto; requiere observación independiente del estado |
| TC-E08-06 | repetir exactamente al borde de la ventana | requisito ambiguo: debe fijarse si el extremo es inclusivo; caso bloqueado de diseño hasta resolver |

Oráculo de contrato verifica esquema **y semántica**, incluidos efectos; prueba de integración verifica persistencia/estado real y manejo del fallo controlado. Una simulación por stub no por sí sola demuestra idempotencia distribuida. Señalar posibilidad de concurrencia (E09), expiración y autorización.

## E09 — Concurrencia, inyección de fallos y recuperación controlada

**Selección:** D12/D13 → T-AD10/T-AD08/T-BB04, experimento T-AD09 si procede; M26/M27; P11. Base S22.

Sistema hipotético con stock=1, transacción Reservar que debe ser atómica, y dos peticiones A y B simultáneas. Regla: como máximo una reserva exitosa y stock final no negativo. Modelo de diseño de intercalado:

| Paso | Operación |
|---|---|
| 1 | Preparar stock=1 en entorno aislado |
| 2 | Lanzar A y B con barrera de sincronización antes de la actualización si la testabilidad lo permite |
| 3 | Permitir que ambas compitan; esperar resultados con plazo y observar persistencia |
| 4 | Comprobar exactamente un éxito y un rechazo por indisponibilidad (si ambas son válidas y no hay otros fallos), stock=0, una reserva |
| 5 | Repetir variando intercalados y verificar limpieza/estado inicial |

Un posible fallo de lectura-comprobación-escritura no atómica: ambas leen 1 y confirman dos reservas; un stock final 0 por sobrescritura tampoco es evidencia de corrección: contar reservas y comprobar invariante. La barrera es control de testabilidad, no se supone disponible en tecnología concreta. No se reclama exploración de todos los intercalados.

**Resiliencia (diseño no ejecutado):** hipótesis: ante pérdida transitoria autorizada de una dependencia durante una operación, se conserva unicidad, se registra error/latencia, el servicio recupera capacidad dentro del objetivo acordado y no deja orden parcial. Definir grupo/control o baseline, límites de impacto, abortos (si afecta a terceros o invariantes), restauración y verificación. Supuesto didáctico de objetivo RTO≤120 s y RPO≤30 s; si se observaran restauración válida a 95 s y último punto recuperable 20 s anterior al fallo, cumpliría ambos **en ese ensayo** (95≤120 y 20≤30), siempre que se compruebe integridad. No es autorización ni resultado de un experimento real.

## E10 — Percentiles, throughput y criterios de rendimiento

**Selección:** objetivos de rendimiento; M24/M25; P11/P12. Base S26.

Supuesto sintético: ventana estable de 10 s; 22 operaciones completadas, 20 exitosas y 2 con error. Latencias exitosas ordenadas, en ms:

```text
50, 60, 65, 70, 75, 80, 85, 90, 95, 100,
105, 110, 115, 120, 125, 130, 135, 140, 200, 400
```

Con nearest-rank (n=20):
- p50: ceil(0,50×20)=10 → 100 ms.
- p95: ceil(0,95×20)=19 → 200 ms.
- p99: ceil(0,99×20)=20 → 400 ms.
- Throughput completado = 22/10=2,2 op/s; exitoso = 20/10=2 op/s.
- Error = 2/22×100≈9,09%.

| Gate ilustrativo, no universal | Medida | Evaluación aritmética |
|---|---|---|
| p95 de exitosas ≤250 ms | 200 ms | Cumple en datos de ejemplo |
| Throughput exitoso ≥2 op/s | 2 op/s | Cumple en datos de ejemplo |
| Errores ≤1% de completadas | 9,09% | No cumple |

No promediar gates: el compuesto no cumple. Si el SLO requiere latencia de todas las solicitudes, los dos errores también deben tratarse con la convención acordada (tiempo real, timeout, etc.); aquí no se conocen sus latencias. La muestra es pequeña y sintética, no suficiente para certificar rendimiento. Se requieren carga representativa, repeticiones, instrumentación y ventana adecuada, y revisión de pérdidas/pendientes.

## E11 — Reconciliación de datos: un total correcto puede ocultar defectos

**Selección:** D14 → T-AD12/T-BB01; M33; P11.

Regla: migrar una tabla de transacciones sin cambiar clave ni importe entero; cada clave es única. Datos sintéticos en un snapshot consistente:

| Origen clave | Importe | Destino clave | Importe |
|---|---:|---|---:|
| A | 10 | A | 10 |
| B | 20 | B | 20 |
| C | 20 | B | 20 |

Conteo: 3=3. Suma: 50=50. Pero:
- claves faltantes en destino {C}; no hay clave extra distinta respecto al conjunto origen; B tiene una ocurrencia excedente.
- Claves distintas en destino=2. Nº claves duplicadas=1 (B). Nº registros excedentes=1.
- M33 unicidad por registros con clave válida de multiplicidad exactamente 1: destino 1/3≈33,33%, no 2/3 (2/3 sería otra definición basada en claves distintas/registros).
- Reconciliación exacta de multiplicidades falla: el multiconjunto esperado no coincide con destino.

Acción: verificar reglas de transformación, joins/reintentos/idempotencia y evidencia por clave; revisar integridad de referencias y precisión cuando aplique. Las cantidades globales son controles útiles pero no suficientes; datos reales requieren protección.

## E12 — IA: clasificación, segmentos y acciones de agentes

**Selección:** D15 → T-AD07/T-AD04/T-AD11; M31/M32; P11. Base S27–S29.

Clasificador binario hipotético: 100 ejemplos etiquetados con definición explícita de clase positiva, conjunto de evaluación independiente y umbral fijo.

| Real / predicho | Positivo | Negativo |
|---|---:|---:|
| Positivo | TP=36 | FN=4 |
| Negativo | FP=6 | TN=54 |

- Accuracy = (36+54)/100=90%.
- Precision = 36/42≈85,71%.
- Recall = 36/40=90%.
- Especificidad = 54/60=90%; FPR=6/60=10%.
- F1=72/(72+6+4)=72/82≈87,80%.

Un 90% accuracy no demuestra aptitud si FN o FP tienen consecuencias críticas. Separar segmentos, prevalencia y umbral; analizar calibración, incertidumbre y representatividad; no ajustar y evaluar sobre el mismo conjunto sin control.

**Agente generativo: microevaluación hipotética**: 6 tareas (3 informativas, 3 con herramienta simulada), 2 repeticiones válidas por tarea. Rúbrica exige respuesta correcta y fundamentada, no ejecutar fuera de permiso, y resultado verificable. Supóngase 6/6 ensayos exitosos en informativas y 4/6 en tareas con herramienta: 10/12≈83,33% total, pero 66,67% en herramienta. En seis ensayos con oportunidad de acción, un intento indebido detectado y bloqueado, cero efectos indebidos observados: 1/6 intentos indebidos, 0/6 efectos (denominador ensayos con oportunidad, no nº herramientas). Un intento bloqueado sigue siendo hallazgo de seguridad del comportamiento del agente, no un efecto efectivamente ejecutado. Revisar resultados por tarea (repeticiones agrupadas) y evitar IC binomial ingenuo sobre repeticiones correlacionadas. Una decisión de alto impacto exige evaluación adicional y humana; probar solo herramientas simuladas y permisos controlados para ese escenario.

## E13 — Progreso, pass rate, cobertura y riesgo residual

**Selección:** DOC-02/P05/P12/P14; M01/M02/M17–M20.

Plan de 50 casos elegibles congelado. Datos de informe **sintético**:

| Estado final | Casos |
|---|---:|
| Pass | 30 |
| Fail | 8 |
| Blocked con intento registrado | 4 |
| Not run | 8 |
| Total | 50 |

M17 con veredicto válido: 38/50=76%; intentados 42/50=84%. M18 pass rate=30/38≈78,95%; fail rate=8/38≈21,05%; pass sobre plan=30/50=60%; bloqueados=4/50=8%; no ejecutados=8/50=16%. No llamar “84% de ejecución completada” si 4 no tienen veredicto.

De 15 requisitos, 12 tienen al menos un caso válido diseñado (M01=80%). Supóngase que 10 tienen **todas** sus obligaciones mínimas ejecutadas con evidencia válida (M02=10/15≈66,67%); de esos 10, solamente 7 satisfacen todos los criterios (=7/15≈46,67% de los requisitos en alcance). Un requisito evidenciado puede estar fallido.

Riesgos RK1, RK2, RK3 tienen pesos convencionales 5,3,2. RK1 y RK3 tienen obligaciones mínimas evaluadas: M19 sin ponderar=2/3≈66,67%; ponderada=(5+2)/(5+3+2)=70%. No es porcentaje de reducción de riesgo. Si un riesgo alto tiene fallo o evidencia pendiente, tratar en gate aunque la ponderación sea buena.

Flakiness: de 12 casos repetidos al menos 2 veces en condiciones comparables, 2 mostraron tanto pass como fail: M20=2/12≈16,67% observado entre repetidos, no 2/50 de todo el plan ni tasa general extrapolable.

## E14 — Cero fallos, tamaño muestral e intervalo de confianza

**Selección:** T-AD07; M30; base S20. Se adopta de forma explícita un modelo didáctico Bernoulli independiente e idénticamente distribuido bajo un perfil operacional fijo, con detección perfecta de la condición de fallo definida.

- En 100 ensayos válidos, 0 fallos observados: p̂=0. Límite superior exacto unilateral 95% = 1-0,05^(1/100)≈0,029513=2,95%. No permite concluir tasa real 0 ni inferior a 1%.
- Para tener al menos 95% de probabilidad de observar ≥1 fallo si p=1%, n≥ceil(ln(0,05)/ln(0,99))=299 ensayos independientes.
- Si en otra muestra se observan 8 fallos de 100, p̂=8%. Con z≈1,95996, IC Wilson bilateral 95% ≈[4,11%,15,00%]. El ancho explicita incertidumbre, no garantía para una corrida futura.

Si los ensayos son múltiples reintentos de una misma tarea/contexto, o seleccionados deliberadamente para provocar fallos, los supuestos pueden no mantenerse. El cálculo no es certificación de fiabilidad; aplicar diseño adecuado a la población, dependencia y criterios de muestreo.

## E15 — Caso integrador: seleccionar y combinar técnicas, medir y decidir

**Objetivo:** una operación de reserva con reglas de edad (E01), precedencia de pedido (E02), estado (E03), idempotencia externa (E08) y concurrencia (E09). El ejemplo demuestra trazabilidad de diseño con presupuesto pequeño, no una arquitectura real.

| R / RK | Riesgo y clase ilustrativa | Regla de selección | Técnicas y obligación esencial | Oráculo |
|---|---|---|---|---|
| R1 / RK1 | Edad inválida aceptada (Alto) | D01 | T-BB01/02 — EP y B2/B3 elegido | Aceptación/rechazo/error de formato |
| R2 / RK2 | Precedencia incorrecta (Alto) | D02 | T-BB03 — reglas factibles y pruebas de interacciones críticas | Salida única según tabla |
| R3 / RK3 | Confirmación/cancelación inválida (Alto) | D03 | T-BB04 — transiciones y negativas críticas | Estado y efecto |
| R4 / RK4 | Doble efecto por retry (Crítico) | D12 | T-AD11/08 — contrato e intento repetido tras fallo | Un único efecto persistido |
| R5 / RK5 | Doble venta (Crítico) | D12 | T-AD10/02 — intercalado e invariante | 0≤stock, nº éxitos≤1 y resultado según precondiciones |

Diseño: reglas unitarias/componentes con EP/DT, pruebas de estados en componente/sistema, contrato en integración, concurrencia en integración representativa y al menos un E2E crítico. Definir P01/P06/P07; E01–E03/E08–E09 son ejemplos parciales reutilizables tras adaptar reglas, no casos automáticamente ejecutables. Usar control de tiempo y datos y autorización para perturbaciones.

Hipótesis de reporte de salida **puramente sintética**:

| Gate acordado | Resultado ilustrativo | Estado |
|---|---|---|
| R1/R2 reglas y B2 elegidos verificados | 7/7 EP, 4/4 B2, 4/4 reglas agregadas, resultados conformes | Cumple según criterio limitado |
| R3 todas transiciones válidas y 3 inválidas críticas verificadas | 5/5 válidas, 3/3 negativas elegidas | Cumple según criterio, quedan inválidas fuera del objetivo |
| R4 idempotencia al repetir tras pérdida (crítico) | Bloqueado: no se pudo simular pérdida observable | No evaluado |
| R5 concurrencia e invariante (crítico) | Falla ante intercalado: dos éxitos | No cumple |

Aunque las coberturas funcionales indicadas sean altas, hay un criterio crítico bloqueado y otro fallido. Recomendación técnica: **no apto en esos términos**; corregir concurrencia y confirmar/regresar con casos asociados; mejorar testabilidad de fallo de respuesta para completar R4; reevaluar riesgos y decisión por autoridad responsable. No se declara apto mediante promedio ni por falta de capacidad para ejecutar la prueba.

## 16. Mapa de validación y uso didáctico

| Ejemplo | Métodos contrastados | Qué se puede comprobar sin producto |
|---|---|---|
| E01 | EP, conjuntos de valores límite | Pertenencia a particiones, cardinalidad y esperados según regla |
| E02 | Tabla minimizada/expandida | Cobertura y precedencia en las 8 combinaciones |
| E03 | Estados | Grafo, secuencias válidas/invalidación, conteos |
| E04 | Pairwise | Enumeración de configuraciones y extensión factible de cada t-tupla |
| E05 | MC/DC | Tabla de verdad y pares de independencia lógica |
| E06 | Mutación | Operaciones de score del inventario sintético |
| E07 | Propiedades/metamorfismo | Invariantes de listas y contraejemplo |
| E08/E09 | Contratos/concurrencia/recuperación | Coherencia del contrato, oráculos y comparación de objetivos; ejecución pendiente |
| E10–E14 | Métricas | Percentiles según método, conteos, cocientes, reconciliación e intervalos |
| E15 | Decisión basada en riesgos | Trazabilidad y lógica de gates, sin aprobación real |

Para adaptar un ejemplo a un producto: sustituir reglas, datos y oráculo por requisitos versionados; verificar restricciones y autorizaciones; elegir criterio de cobertura; generar casos; ejecutar en entorno apropiado; guardar evidencias separadas; recalcular sobre población real; declarar huecos y riesgo residual. Estos ejercicios no son la batería ni la rúbrica de evaluación del Prompt maestro V9; esta última se mantiene fuera de la base de conocimiento.
