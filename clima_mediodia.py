"""Prueba en papel: casi favoritos de temperatura máxima al mediodía (Kalshi).

Hipótesis (estudio del 19-dic con datos oct-dic): a las 12 pm hora local, los
contratos de 90-97¢ de "temperatura máxima" ganan más de lo que cuestan
(+2,5¢ por contrato después de comisión). Ciudades de la regla: NY, Chicago,
Los Ángeles, Austin y Filadelfia. Miami y Denver se anotan solo para comparar.

No compra nada. Cada corrida:
  1) si en una ciudad son entre 12:00 y 12:59 locales, anota los contratos
     (lado SÍ o NO) que cuestan entre 90 y 97¢;
  2) revisa las anotaciones sin resultado y les pone el resultado de Kalshi.
Todo queda en clima_mediodia.csv. Regla fijada antes de empezar (19-dic):
4 semanas; si las 5 ciudades de la regla dan +1,5¢ por contrato o más,
se prueba con dinero mínimo; si no, se descarta.
"""
import csv
import math
import os
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import requests

KALSHI = "https://api.elections.kalshi.com/trade-api/v2"
ARCHIVO = "clima_mediodia.csv"
CAMPOS = ["fecha_local", "ciudad", "regla", "ticker", "rango", "lado", "precio",
          "hora_utc", "resultado", "gano", "pnl_contrato"]
CIUDADES = {  # serie: (nombre, zona horaria, entra en la regla)
    "KXHIGHNY": ("Nueva York", "America/New_York", True),
    "KXHIGHCHI": ("Chicago", "America/Chicago", True),
    "KXHIGHLAX": ("Los Angeles", "America/Los_Angeles", True),
    "KXHIGHAUS": ("Austin", "America/Chicago", True),
    "KXHIGHPHIL": ("Filadelfia", "America/New_York", True),
    "KXHIGHMIA": ("Miami", "America/New_York", False),
    "KXHIGHDEN": ("Denver", "America/Denver", False),
}
P_MIN, P_MAX = 0.90, 0.97
MESES = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


def get(ruta, **params):
    r = requests.get(KALSHI + ruta, params=params, timeout=25)
    r.raise_for_status()
    return r.json()


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def comision(p):
    return math.ceil(round(7 * p * (1 - p), 6)) / 100


def leer():
    if not os.path.exists(ARCHIVO):
        return []
    with open(ARCHIVO, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def guardar(filas):
    with open(ARCHIVO, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        w.writeheader()
        w.writerows(filas)


def anotar(filas, ahora):
    hechas = {(f["fecha_local"], f["ciudad"]) for f in filas}
    nuevas = 0
    for serie, (nombre, zona, regla) in CIUDADES.items():
        local = ahora.astimezone(ZoneInfo(zona))
        fecha = local.strftime("%Y-%m-%d")
        if local.hour != 12 or (fecha, nombre) in hechas:
            continue
        evento = f"{serie}-{local:%y}{MESES[local.month - 1]}{local:%d}"
        try:
            mks = get("/markets", event_ticker=evento, limit=100).get("markets", [])
        except Exception as e:
            print(nombre, "error:", repr(e))
            continue
        print(nombre, evento, len(mks), "mercados")
        for m in mks:
            ask, bid = num(m.get("yes_ask_dollars")), num(m.get("yes_bid_dollars"))
            opciones = []
            if ask is not None and P_MIN <= ask < P_MAX:
                opciones.append(("SI", ask))
            if bid is not None and P_MIN <= round(1 - bid, 2) < P_MAX:
                opciones.append(("NO", round(1 - bid, 2)))
            for lado, precio in opciones:
                filas.append(dict(fecha_local=fecha, ciudad=nombre, regla="si" if regla else "no",
                                  ticker=m["ticker"], rango=m.get("yes_sub_title", ""), lado=lado,
                                  precio=f"{precio:.2f}", hora_utc=ahora.strftime("%Y-%m-%dT%H:%M"),
                                  resultado="", gano="", pnl_contrato=""))
                nuevas += 1
        if not any(f["fecha_local"] == fecha and f["ciudad"] == nombre for f in filas):
            # sin contratos en el rango: se deja constancia para no repetir la ciudad hoy
            filas.append(dict(fecha_local=fecha, ciudad=nombre, regla="si" if regla else "no",
                              ticker="", rango="", lado="ninguno", precio="", hora_utc=ahora.strftime("%Y-%m-%dT%H:%M"),
                              resultado="-", gano="", pnl_contrato=""))
    return nuevas


def liquidar(filas):
    hechas = 0
    for f in filas:
        if f["resultado"] or not f["ticker"]:
            continue
        try:
            m = get(f"/markets/{f['ticker']}").get("market", {})
        except Exception as e:
            print(f["ticker"], "error:", repr(e))
            continue
        res = m.get("result")
        if res not in ("yes", "no"):
            continue
        gano = (res == "yes") == (f["lado"] == "SI")
        p = float(f["precio"])
        f["resultado"] = res
        f["gano"] = "si" if gano else "no"
        f["pnl_contrato"] = f"{(1 if gano else 0) - p - comision(p):.4f}"
        hechas += 1
    return hechas


def resumen(filas):
    ok = [f for f in filas if f["regla"] == "si" and f["pnl_contrato"]]
    if not ok:
        return "Sin resultados todavía."
    pnl = sum(float(f["pnl_contrato"]) for f in ok)
    gan = sum(f["gano"] == "si" for f in ok)
    return (f"Regla (5 ciudades): {len(ok)} contratos, {gan} ganados ({100 * gan / len(ok):.1f}%), "
            f"{100 * pnl / len(ok):+.2f}¢ por contrato")


def main():
    ahora = datetime.now(timezone.utc)
    filas = leer()
    n = anotar(filas, ahora)
    s = liquidar(filas)
    guardar(filas)
    print(f"Anotados {n}, liquidados {s}. {resumen(filas)}")


if __name__ == "__main__":
    main()
