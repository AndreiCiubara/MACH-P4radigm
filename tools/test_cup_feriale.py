"""Il CUP conta i giorni feriali: l'agenda salta il weekend (catalogo solo feriale, 24 minuti reali al giorno).

Uso, dalla cartella della repo: python tools/test_cup_feriale.py
- Orizzonte B (2 giorni) e D (5 giorni): giorni feriali, non 48 / 120 ore di calendario. Caso 211:
  giovedi' 19 alle 23:17 d'agenda Gorla offre lunedi' 23 alle 10:30 e alle 12:00; con le ore di
  calendario il CUP chiudeva la finestra sabato e le scartava.
- L'orologio d'agenda estrapolato dal tempo reale non entra nel weekend: venerdi' 23:00 + 2 ore
  e' lunedi' 01:00, non sabato.
"""

import importlib.util
import os
import sys
from datetime import datetime, timedelta, timezone

from city_sdk.city import LEDGER, Message

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location(
    "cup", os.path.join(REPO, "asst", "booking_centre", "agent", "agent.py"))
cup = importlib.util.module_from_spec(spec)
sys.modules["cup"] = cup  # dataclasses need the module registered
spec.loader.exec_module(cup)

FAILS = []


def check(name, cond):
    print(("  PASS " if cond else "  FAIL ") + name)
    if not cond:
        FAILS.append(name)


TZ = timezone(timedelta(hours=1))
THU = datetime(2026, 11, 19, 23, 17, tzinfo=TZ)  # giovedi' 19, 23:17 d'agenda (caso 211)


def line(slot_id, when, day, doc="asst-bicocca-h1"):
    return (f"slot_id={slot_id} doctor_id={doc} facility=agent:p/hosp procedure=VIS-FIS "
            f"at={when} day={day} free=1")


MON_1030 = line("S-mon-1", "2026-11-23T10:30:00+01:00", "mon")
MON_1200 = line("S-mon-2", "2026-11-23T12:00:00+01:00", "mon")
TUE_1030 = line("S-tue", "2026-11-24T10:30:00+01:00", "tue")
WED_1030 = line("S-wed", "2026-11-25T10:30:00+01:00", "wed")
FRI_1030 = line("S-fri", "2026-11-27T10:30:00+01:00", "fri", doc="asst-bicocca-h2")


def ids(slots):
    return [s["slot_id"] for s in slots]


print("CUP - orizzonte B sui giorni feriali (fitting)")
got = ids(cup.fitting([MON_1030, MON_1200, TUE_1030], now=THU, priority="B", lang="it"))
check("giovedi' 23:17 + B: lunedi' 10:30 e 12:00 dentro (caso 211)", got == ["S-mon-1", "S-mon-2"])
check("giovedi' 23:17 + B: martedi' 10:30 oltre i due giorni, fuori", "S-tue" not in got)

print("CUP - orizzonte D sui giorni feriali (fitting)")
got = ids(cup.fitting([WED_1030, FRI_1030, TUE_1030], now=THU, priority="D", lang="it"))
check("giovedi' 23:17 + D: mercoledi' 25 (quarto giorno feriale) dentro", "S-wed" in got)
check("giovedi' 23:17 + D: venerdi' 27 oltre i cinque giorni feriali, fuori", "S-fri" not in got)

print("CUP - orizzonte B sui giorni feriali (offerte dei partner)")
PARTNER = "agent:altra/hospital"
CIT = "citizen:t/c-1"
offer = (f"offer offer_id=po-1 slot_id=S-9 doctor_id=D-3 facility={PARTNER} procedure=VIS-FIS "
         "agenda_date=2026-11-23T10:30:00+01:00 agenda_day=mon expiry=2026-11-23T10:30:00+01:00 "
         "priority=B request_id=rq-1")
chat = [
    Message(type="chat", sender=CIT, recipient="agent:noi/cup", msg_id="m1", need_id="N-1",
            body={"text": "need.request rx=prescription_number-X"}),
    Message(type="chat", sender=PARTNER, recipient="agent:noi/cup", msg_id="m2", need_id="N-1",
            body={"text": offer}),
]
slots, _ = cup._cup_partner_slots(chat, {PARTNER: "rq-1"}, "VIS-FIS", "B", THU, CIT, set())
check("partner: giovedi' 23:17 + B tiene l'offerta di lunedi' 10:30", len(slots) == 1)

print("CUP - l'orologio d'agenda salta il weekend")
read = "2026-11-21T00:40:00Z"
row = Message(type="chat", sender=LEDGER, recipient="agent:noi/cup", msg_id="ag", need_id="N-1",
              body={"text": "agenda agenda_now=2026-11-20T23:00:00Z"}, sent_at=read)
later = datetime(2026, 11, 21, 0, 42, tzinfo=timezone.utc)
check("venerdi' 23:00 + 2 minuti reali (2 ore d'agenda) = lunedi' 01:00, non sabato",
      cup._agenda_now([row], later) == datetime(2026, 11, 23, 1, 0, tzinfo=timezone.utc))
row = Message(type="chat", sender=LEDGER, recipient="agent:noi/cup", msg_id="ag", need_id="N-1",
              body={"text": "agenda agenda_now=2026-11-18T09:00:00Z"}, sent_at=read)
later = datetime(2026, 11, 21, 0, 45, tzinfo=timezone.utc)
check("a meta' settimana l'orologio non cambia: mercoledi' 09:00 + 5 ore = mercoledi' 14:00",
      cup._agenda_now([row], later) == datetime(2026, 11, 18, 14, 0, tzinfo=timezone.utc))
row = Message(type="chat", sender=LEDGER, recipient="agent:noi/cup", msg_id="ag", need_id="N-1",
              body={"text": "agenda agenda_now=2026-11-20T09:00:00Z"}, sent_at=read)
later = datetime(2026, 11, 21, 0, 40, tzinfo=timezone.utc) + timedelta(minutes=30)
check("venerdi' 09:00 + 30 minuti reali (30 ore) = lunedi' 15:00",
      cup._agenda_now([row], later) == datetime(2026, 11, 23, 15, 0, tzinfo=timezone.utc))

print("FALLITE:", FAILS if FAILS else "nessuna")
sys.exit(1 if FAILS else 0)
