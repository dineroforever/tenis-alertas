# Registro de cambios de los bots

Regla: antes de cambiar algo, leer este archivo y el historial del repo.
Cambios técnicos (fallos, registros, fiabilidad): se hacen y se avisa a Roberto después.
Cambios de estrategia u operación (filtros, edge, reglas de bloqueo, tamaño, frenos, horarios, modo real/paper): solo con el "sí" explícito de Roberto.
Cada cambio se anota aquí: fecha · qué · por qué · quién aprobó.

## Diciembre 2026

- **15-dic** · **Regla de decisión a las 100 operaciones reales** (suma de todas las pruebas; al 15-dic van 86, −$3,59) · se evalúa sin cambiar nada antes: (1) si el resultado real de las 100 ops es ≤ $0 → se apaga el bot real y el workflow, y se cancela Apify; (2) si es > $0 pero la ganancia mensual proyectada con el tamaño actual no cubre el gasto de Apify (~$50/mes) → Roberto decide entre subir capital por etapas o apagar; (3) solo si cubre Apify y las ops aguantando hasta la liquidación (desde 13-dic) van mejor que la salida vieja en sombra → se sigue. Claude avisa a Roberto al llegar a 100 con los números · para decidir con datos y no con el ánimo del día · aprobado por Roberto.
- **12-dic** · Real: deja de vender por valor justo y aguanta cada posición hasta que Kalshi liquide; la venta por valor justo se anota como "venta_sombra" en `real_ops.csv` y se avisa por Telegram (🟡) para comparar. Variable `REAL_SALIDA` (liquidacion / valor_justo) (`kalshi_real.py`) · con los resultados finales de Kalshi: en las 79 ops reales el jugador comprado ganó 39 (49%) a un precio medio de 41¢; resultado real −$2,83 vs +$28,40 aguantando (las ventas recortaron $75 en ganadoras y ahorraron $44 en perdedoras); en 5.600 momentos el precio de Kalshi predice mejor que el modelo (Brier 0,234 vs 0,240), así que vender cuando el modelo dice que ya no vale no tiene base; el paper sobrestimaba las ventas (auditoría oct) · se evalúa a las 25 ops comparando real aguantando vs sombra · excepción a la congelación del 27-nov, aprobada por Roberto.
- **8-dic** · Real: arranca la prueba 4 de 25 ops con las mismas reglas (5% del saldo, tope diario $7,50, freno $15 desde el máximo o 5 pérdidas seguidas, edge mínimo 5 pp, pausa 9 pm–7 am) (`alertas.yml`) · la prueba 3 terminó con 25 ops (24 en el registro al 8-dic: 12 ganadas, −$2,32); acumulado real ≈70 ops, ≈+$6,80; reglas siguen congeladas hasta 100 ops reales · el 1–2 dic se perdieron 13 compras por la verificación de ubicación de Kalshi vencida · aprobado por Roberto.

## Noviembre 2026

- **27-nov** · Edge mínimo para operar vuelve a 5 pp (antes 7 pp); se mantiene la pausa de 9 pm a 7 am. Son las reglas de la versión con mejor resultado en real (V1/V2: 30 ops, +$19,02) (`tenis_alertas.py`) · en real, la franja 5–7 pp ganó (21 ops, +$12,19) y la de 7–10 pp perdió (27 ops, −$8,12); la caída del 15–18 nov coincidió con una mala racha también en paper, no con un cambio de código · **reglas de estrategia congeladas hasta 100 operaciones reales**: solo cambios técnicos hasta entonces · aprobado por Roberto.
- **22-nov** · Edge mínimo para operar (paper y real): 7 pp (antes 5 pp); las señales de 5–7 pp pasan a sombra con el motivo "edge<7" para seguir midiéndolas (`tenis_alertas.py`, `resumen.py`) · tras comisiones (~3,5 pp por operación) la franja 5–7 pp casi no gana: fase 3 +4,5% (44 ops) vs 7–10 pp +19,4% (35 ops); en todo el paper +12,4% vs +23,8% · aprobado por Roberto.
- **22-nov** · Real: arranca la prueba 3 de 25 ops con las mismas reglas (5% del saldo, tope diario $7,50, freno $15 desde el máximo o 5 pérdidas seguidas); el contador ahora también se reinicia si la prueba anterior terminó por freno (`kalshi_real.py`, `alertas.yml`) · la prueba 2 se detuvo el 18-nov por el freno de $15 (20 ops, −$7,65); desde entonces el paper lleva 11 ops, 6 ganadas, +26,4% · aprobado por Roberto.
- **16-nov** · Tope diario de Apify se queda en $1,75 también entre semana (no vuelve a $1,50) · con $1,50 el presupuesto se acabaría ~5 pm y se perdería parte de la mejor franja (3–8 pm); diciembre se espera de poca actividad y en enero se revisa según la actividad y el capital · aprobado por Roberto.
- **16-nov** · Pausa nocturna: de 9 pm a 7 am (antes 9 pm–12 am y 2–5 am) (`tenis_alertas.py`) · en real, las entradas de 12–7 am llevaban 10 ops, 2 ganadas, −$11,21; el tope de Apify se agotaba ~3 pm y se perdía la tarde (3–8 pm: 9 ops, 7 ganadas, +$14,62) · aprobado por Roberto.
- **13-nov** · Si Kalshi rechaza una orden porque el servidor de GitHub está en Washington, el bot avisa, termina la ronda y arranca otra en otro servidor (máx. 3 por hora) (`kalshi_real.py`, `tenis_alertas.py`) · segunda vez en 10 días (3-nov y 13-nov), cada vez se perdían hasta 6 h de compras reales · técnico, aprobado por Roberto.
- **13-nov** · Tope diario de Apify a $1,75 para el fin de semana (vuelve a $1,50 el lunes) · el sábado y domingo anteriores se llegó al tope; el mes cabe en los $47 · aprobado por Roberto.
- **13-nov** · El aviso de tope de Apify dice la hora de reinicio correcta en invierno (7 p. m. Miami) · técnico.
- **12-nov** · Los registros públicos de GitHub ya no muestran saldo, posiciones ni gasto de Apify (`kalshi_real.py`, `tenis_alertas.py`, `prueba-orden.yml`); el detalle sigue llegando por Telegram · el repo es público · técnico, aprobado por Roberto.
- **12-nov** · Aviso por Telegram cuando la verificación de ubicación de Kalshi está por vencer o vencida (`kalshi_real.py`) · una compra falló por tenerla vencida · técnico.
- **12-nov** · La siguiente ronda se encadena también tras cancelar una a mano (`alertas.yml`) · antes el bot quedaba parado · técnico.
- **12-nov** · El token de Apify se limpia de espacios/saltos/comillas y se diagnostica al arrancar (`tenis_alertas.py`) · incidente de seguridad de Apify, el token nuevo daba 401 · técnico.
- **12-nov** · Clima (paper): regla simple (favorito 40–60¢, spread ≤2¢, sin filtro de volumen ni de edge) y solo un resumen diario por Telegram; workflow de clima reactivado (estaba desactivado desde el 12-oct) · backtest ago–oct: la regla simple ≈ +4% en 798 ops, la anterior −6,7% · aprobado por Roberto.
- **12-nov** · NBA: horario automático apagado en paper y backtest · sin edge (backtest −3,6%, paper −9,6%) · aprobado por Roberto.
- **12-nov** · Sin señal de ejemplo en corridas manuales (`alertas.yml`, PRUEBA_SENAL=0) · confundía · técnico.
- **11-nov** · Pausa nocturna: de 9 pm a 12 am y de 2 a 5 am (antes 11 pm–6 am) · la franja 12–2 am (Asia) daba 8 señales en 11 días y la de 9 pm–12 am solo 1 · aprobado por Roberto.
- **11-nov** · Paper: partidos con menos de $300k de volumen pasan a sombra, igual que el real · aprobado por Roberto.
- **11-nov** · Resumen diario: Fase 3 sin partidos de <$300k y evaluación automática a las 50 ops · aprobado por Roberto.
- **9/10-nov** · Rondas largas (hasta 5 h 45 min) encadenadas con repository_dispatch; pausa nocturna dentro del bot · GitHub se saltaba rondas programadas · aprobado por Roberto (otro chat).
- **8-nov** · Prueba 2 de 25 operaciones reales con las mismas reglas; módulo de variables extra (`extras.py`) en paper · aprobado por Roberto (otro chat).
- **4-nov** · Freno real: 5 pérdidas seguidas (antes 8 acumuladas) · aprobado por Roberto.
- **3-nov** · Tope diario de Apify $1,50 entre semana (hasta $1,75 fines de semana si hace falta) · aprobado por Roberto.

## Octubre 2026

- **31-oct** · Paper: precio de Kalshi pedido al momento de entrar y salir (antes, el del inicio del ciclo) · la auditoría mostró salidas a precios que no existían · técnico.
- **30-oct** · NBA: avisos de Telegram apagados · aprobado por Roberto.
- **30-oct** · Real: saldo del exchange 3 (tenis) · Kalshi separa el saldo por exchange · técnico.
- **29-oct** · Real: órdenes por el endpoint V2 de Kalshi · el V1 devolvía 410 · técnico.
- **28-oct** · Real: reintentos ante 429 de Kalshi · técnico.
- **27-oct** · Real activado (prueba 1 de 25 ops) · aprobado por Roberto.
