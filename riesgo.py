#!/usr/bin/env python3
"""Muro de riesgo en codigo, sin IA. Para la fase con dinero real (despues de la prueba).
Respuesta: SI o NO, con el motivo. Los limites estan en limites.json.

Ejemplo:
  python3 riesgo.py --saldo 35 --invertido 10 --perdida-hoy 1.2 --stops-hoy 1 \
                    --importe 5 --stop-pct 30 --cubo loteria --contrato-limpio si
"""
import argparse, json, os, sys

L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "limites.json")))

ap = argparse.ArgumentParser()
ap.add_argument("--saldo", type=float, required=True, help="saldo total de la cuenta en $")
ap.add_argument("--invertido", type=float, required=True, help="$ ya invertidos en posiciones abiertas")
ap.add_argument("--perdida-hoy", type=float, required=True, help="$ perdidos hoy (positivo)")
ap.add_argument("--stops-hoy", type=int, required=True)
ap.add_argument("--importe", type=float, required=True, help="$ de la nueva entrada")
ap.add_argument("--stop-pct", type=float, required=True, help="distancia del stop en %% (ej. 30)")
ap.add_argument("--cubo", choices=["loteria", "principal"], required=True)
ap.add_argument("--contrato-limpio", choices=["si", "no"], required=True,
                help="sin honeypot, mint, freeze, fee modificable ni transfer hook")
a = ap.parse_args()

no = []
if a.perdida_hoy >= L["perdida_diaria_max_usd"]:
    no.append("limite diario de perdida alcanzado (%.2f $ >= %.2f $)" % (a.perdida_hoy, L["perdida_diaria_max_usd"]))
if a.stops_hoy >= L["stops_diarios_max"]:
    no.append("%d stops hoy: dia cerrado" % a.stops_hoy)
if a.saldo <= L["freno_cuenta_usd"]:
    no.append("cuenta en el freno (%.2f $ <= %.2f $)" % (a.saldo, L["freno_cuenta_usd"]))
if (a.invertido + a.importe) / a.saldo * 100 > L["max_invertido_pct"]:
    no.append("superaria el %d %% invertido (%.0f %%)" % (L["max_invertido_pct"], (a.invertido + a.importe) / a.saldo * 100))
if a.importe > L["tamano_max_usd"][a.cubo]:
    no.append("importe %.2f $ > maximo %.2f $ para %s" % (a.importe, L["tamano_max_usd"][a.cubo], a.cubo))
if a.stop_pct > L["stop_max_pct"][a.cubo]:
    no.append("stop -%.0f %% mas lejos que el maximo -%d %%" % (a.stop_pct, L["stop_max_pct"][a.cubo]))
if a.contrato_limpio != "si":
    no.append("contrato con rechazo duro")

if no:
    print("NO. " + "; ".join(no))
    sys.exit(1)
riesgo = a.importe * a.stop_pct / 100
print("SI. Entrada de %.2f $ con stop -%.0f %% (riesgo ~%.2f $). Margen hoy: %.2f $ y %d stops." % (
    a.importe, a.stop_pct, riesgo, L["perdida_diaria_max_usd"] - a.perdida_hoy, L["stops_diarios_max"] - a.stops_hoy))
