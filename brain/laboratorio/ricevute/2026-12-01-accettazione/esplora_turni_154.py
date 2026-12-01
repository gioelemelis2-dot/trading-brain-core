"""Esplorazione: concorrenza a turni fissati sulla STESSA prenotazione P1."""
import unittest
from unittest import mock
from brain.laboratorio.tests.test_esegui_verifica import Percorso, EV, RV, C, S, setUpModule, tearDownModule  # noqa


class Esplora(Percorso):
    def test_T1_prima_finisce_poi_seconda_autorizza(self):
        scheda = self.prepara()
        vero = RV.autorizza
        stato = {"fatta": False, "esito_A": None}

        def autorizza(*a, **k):
            if not stato["fatta"]:                       # B è arrivata all'autorizzazione: prima corre A per intero
                stato["fatta"] = True
                stato["esito_A"] = self.esegui(scheda, rapporto=self.d / "rA.txt")
                print("\nT1 A:", stato["esito_A"]["esito_tecnico"], stato["esito_A"]["esito"])
                print("T1 chiamate dopo A:", list(self.chiamate))
            return vero(*a, **k)
        with mock.patch.object(RV, "autorizza", side_effect=autorizza):
            try:
                r = self.esegui(scheda, rapporto=self.d / "rB.txt")
                print("T1 B:", r["esito_tecnico"], r["esito"])
            except Exception as e:
                print("T1 B eccezione:", type(e).__name__, e)
        print("T1 chiamate totali:", self.chiamate)
        s = RV.stato(self.riserva)
        print("T1 aperture:", [(x["id"], x["j"], x["esito"]) for x in s["aperture"]])
        print("T1 esecuzioni:", [(e["ruolo"], e.get("prenotazione")) for e in S.leggi(self.registro)["esecuzioni"]])

    def test_T2_prima_autorizzata_sta_leggendo_seconda_autorizza(self):
        scheda = self.prepara()
        vero_carica = C.carica.side_effect
        stato = {"fatta": False}

        def carica(*a, **k):
            if a[4] == "verifica" and not stato["fatta"]:   # A è autorizzata e sta per leggere: corre B per intero
                stato["fatta"] = True
                try:
                    rb = self.esegui(scheda, rapporto=self.d / "rB.txt")
                    print("\nT2 B:", rb["esito_tecnico"], rb["esito"])
                except Exception as e:
                    print("\nT2 B eccezione:", type(e).__name__, e)
                print("T2 chiamate dopo B:", list(self.chiamate))
            return vero_carica(*a, **k)
        with mock.patch.object(C, "carica", side_effect=carica):
            try:
                r = self.esegui(scheda, rapporto=self.d / "rA.txt")
                print("T2 A:", r["esito_tecnico"], r["esito"])
            except Exception as e:
                print("T2 A eccezione:", type(e).__name__, e)
        print("T2 chiamate totali:", self.chiamate)
        s = RV.stato(self.riserva)
        print("T2 aperture:", [(x["id"], x["j"], x["esito"]) for x in s["aperture"]])
        print("T2 esecuzioni:", [(e["ruolo"], e.get("prenotazione")) for e in S.leggi(self.registro)["esecuzioni"]])


if __name__ == "__main__":
    unittest.main()
