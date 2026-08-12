#!/usr/bin/env python3
"""
Generuje MAPĘ POLSKIEGO PRAWA z danych pobranych przez pobierz_ustawy.py.

Wejście : data/raw_du/*.json  (surowe odpowiedzi API ELI Sejmu)
Wyjście : prawo/MAPA-PRAWA.md            – indeks główny + statystyki
          prawo/dziedziny/<slug>.md      – wykaz ustaw w dziedzinie
          prawo/ustawy.csv               – pełna tabela maszynowo czytelna
          prawo/statystyki.json          – liczby do rejestru problemów

Uruchomienie:
    python3 tools/pobierz_ustawy.py     # ~2 min, pobiera Dz.U. 1918-dziś
    python3 tools/generuj_mape.py
"""
import csv
import glob
import json
import os
import re
import unicodedata
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RAW = os.path.join(ROOT, "data", "raw_du")
OUT = os.path.join(ROOT, "prawo")

# Statusy oznaczające akt pozostający w mocy.
W_MOCY = {"obowiązujący", "akt posiada tekst jednolity"}

# Kolejność ma znaczenie — pierwszy trafiony wzorzec wygrywa.
DZIEDZINY = [
    ("epizodyczne", "Ustawy epizodyczne, okolicznościowe i jednostkowe",
     r"o nadaniu (nowej )?(nazwy|imienia)|nadaniu .{0,60}(imienia|nazwy)|"
     r"o ustanowieniu (Dnia|Roku|Narodowego Dnia|Święta)|"
     r"o utworzeniu (Uniwersytetu|Akademii|Politechniki|Państwowej Wyższej|Uczelni)|"
     r"o przywróceniu .{0,60}nazwy|o zmianie nazwy|"
     r"o dokończeniu budowy|o szczególnych rozwiązaniach związanych z organizacją|"
     r"o ustanowieniu Narodowego|o Narodowym Dniu|o ustanowieniu programu wieloletniego|"
     r"o uchyleniu ustawy"),
    ("ustroj", "Ustrój państwa i prawo konstytucyjne",
     r"konstytucj|ordynacj[ai] wyborcz|kodeks wyborcz|referend|partiach polityczn|"
     r"wykonywaniu mandatu pos|Rzeczniku Praw|Najwyższej Izbie Kontroli|"
     r"Trybunale Stanu|godle|hymnie|barwach|języku polskim|obywatelstw|"
     r"Radzie Ministrów|działach administracji rządowej|Kancelarii Prezydenta|"
     r"Prokuratorii Generalnej|wynagrodzeniu osób zajmujących kierownicze stanowiska|"
     r"ograniczeniu prowadzenia działalności gospodarczej przez osoby|"
     r"Radzie Dialogu Społecznego|Radzie Gabinetowej|orderach i odznaczeniach|"
     r"Przepisy wprowadzające|Rady Państwa"),
    ("miedzynarodowe", "Umowy międzynarodowe i Unia Europejska",
     r"ratyfikacj|umowach międzynarodowych|wypowiedzeni[au] .{0,40}(umow|konwencj)|"
     r"współpracy Rady Ministrów z Sejmem|Unii Europejskiej|wspólnot|"
     r"Traktat|Konwencj|Europejskiego Banku|Międzynarodow(ego|ej) (Bank|Fund|Agenc)"),
    ("sady", "Sądy, trybunały, prokuratura, zawody prawnicze",
     r"Trybunale Konstytucyjnym|Sądzie Najwyższym|ustroju sądów|Krajowej Radzie Sądownictwa|"
     r"prokurat|adwokat|radcach prawnych|notari|komornik|biegłych|ławnik|sądow|sądach|"
     r"Naczelnym Sądzie Administracyjnym|postępowaniu przed sądami|"
     r"kosztach sądowych|mediacj|arbitraż|Krajowej Szkole Sądownictwa|"
     r"skardze na naruszenie prawa strony|odpowiedzialności za naruszenie"),
    ("karne", "Prawo karne, wykroczenia, wykonawcze",
     r"Kodeks karny|Kodeks postępowania karnego|Kodeks wykroczeń|wykroczen|"
     r"karn[oy]-?skarbow|odpowiedzialności podmiotów zbiorowych|Służbie Więziennej|"
     r"świadku koronnym|narkomani|amnesti|abolicj|przestępc|przestępst|"
     r"przeciwdziałaniu praniu pieniędzy|Krajowym Rejestrze Karnym|"
     r"nieletni|resocjalizacj|zakładach poprawczych|przepadku"),
    ("cywilne", "Prawo cywilne, rodzinne, spadkowe, mieszkaniowe",
     r"Kodeks cywilny|Kodeks postępowania cywilnego|Kodeks rodzinny|Prawo prywatne międzynarodowe|"
     r"księgach wieczystych|własności lokali|spółdzielniach mieszkaniowych|ochronie praw lokatorów|"
     r"najm|dziedziczen|Prawo spadkowe|mieszkani|lokal[ai]|"
     r"Krajowym Zasobie Nieruchomości|dodatkach mieszkaniowych|"
     r"pomocy państwa w nabyciu|zbywania mieszkań|towarzystwach budownictwa"),
    ("gospodarka", "Działalność gospodarcza, spółki, rynek",
     r"Kodeks spółek|Prawo przedsiębiorców|swobodzie działalności gospodarczej|"
     r"Krajowym Rejestrze Sądowym|Prawo upadłościowe|Prawo restrukturyzacyjne|"
     r"ochronie konkurencji|nieuczciw|prawach konsumenta|konsument|"
     r"zamówień publicznych|zamówieniach publicznych|partnerstwie publiczno-prywatnym|"
     r"rzemiośle|obrocie z zagranicą|przedsiębiorc|gospodarcz|komercjalizacj|"
     r"prywatyzacj|przedsiębiorstwach państwowych|spółdzielni|"
     r"wspieraniu nowych inwestycji|specjalnych strefach ekonomicznych|"
     r"Polskiej Agencji Rozwoju|handlu|towarach|usługach płatniczych|"
     r"jakości handlowej|normalizacji|systemach oceny zgodności|akredytacji"),
    ("finanse", "Podatki, finanse publiczne, rynek finansowy",
     r"podatk|Ordynacja podatkowa|akcyz|finansach publicznych|rachunkowości|"
     r"Prawo bankowe|bank|Narodowym Banku Polskim|obrocie instrumentami finansowymi|"
     r"ofercie publicznej|funduszach inwestycyjnych|ubezpieczeni|"
     r"nadzorze nad rynkiem|Krajowej Administracji Skarbowej|budżet|"
     r"opłat|cł[ao]|Prawo celne|dochodach jednostek samorządu|"
     r"finansow|kredyt|pożyczk|obligacj|papierach wartościowych|"
     r"Bankowym Funduszu Gwarancyjnym|poręczeniach i gwarancjach|"
     r"grach hazardowych|monopolu|dotacj|rekapitalizacji|zobowiązań"),
    ("praca", "Prawo pracy i zabezpieczenie społeczne",
     r"Kodeks pracy|pracownik|pracodawc|związkach zawodowych|wynagrodz|"
     r"emerytur|rent[ay]|ubezpieczeń społecznych|świadcz|zatrudnien|"
     r"promocji zatrudnienia|rynku pracy|pomocy społecznej|rodzinie zastępczej|"
     r"wspieraniu rodziny|Państwowej Inspekcji Pracy|bezpieczeństwie i higienie|"
     r"niepełnosprawn|kombatant|weteran|zasiłk|dodatku|"
     r"prawach emerytalnych|Funduszu Pracy|Funduszu Gwarantowanych Świadczeń|"
     r"strajk|sporów zbiorowych|urlop"),
    ("zdrowie", "Ochrona zdrowia",
     r"zdrow|leczni|Prawo farmaceutyczne|lek(i|ów|ach)|wyrobach medycznych|zawodach lekarza|"
     r"pielęgniar|położn|ratownictwie medycznym|Narodowym Funduszu Zdrowia|"
     r"chorób|zakaźn|refundacji|krwiodawstw|transplantacj|"
     r"medyczn|medycyn|onkolog|kardiolog|farmaceut|diagnost|psycholog|uzależnie|przeszczepian|komórek, tkanek|wychowaniu w trzeźwości|wsparciu kobiet w ciąży|"
     r"alkohol|tytoniow|epidemi"),
    ("edukacja", "Oświata, szkolnictwo wyższe, nauka",
     r"Prawo oświatowe|systemie oświaty|oświat|Karta Nauczyciela|nauczyciel|"
     r"szkolnictwie wyższym|Polskiej Akademii Nauk|instytutach badawczych|"
     r"Narodowym Centrum (Badań|Nauki)|nauk[iową]|szkol|uczeln|student|doktor|"
     r"kwalifikacjach|kształcen|egzamin|Sieci Badawczej|Instytucie|Instytutu|Akademii Teologicznej|umiejętnoś"),
    ("samorzad", "Samorząd terytorialny i administracja publiczna",
     r"samorząd|wojewodzie i administracji|Kodeks postępowania administracyjnego|"
     r"służbie cywilnej|urzędnik|dostępie do informacji publicznej|"
     r"petycj|ponownym wykorzystywaniu|ewidencji ludności|dowodach osobistych|"
     r"aktach stanu cywilnego|nieodpłatnej pomocy prawnej|lobbing|"
     r"gmin|powiat|województw|podziale terytorialnym|administracji|"
     r"egzekucyjnym w administracji|opłacie skarbowej|zaświadcz|"
     r"archiw|statystyce publicznej|rejestr"),
    ("srodowisko", "Środowisko, rolnictwo, gospodarka wodna",
     r"środowisk|Prawo wodne|Prawo łowieckie|las(ach|ów|y)|leśn|"
     r"odpad|opakowan|przyrod|zwierząt|roln|rybac|rybołówstw|ryback|"
     r"gruntach|nasiennictw|weterynaryj|żywnoś|klimat|emisj|"
     r"ogrodach działkowych|zbiornik|melioracj|ochronie gruntów|"
     r"produktach biobójczych|chemiczn|substancj|nawoz|paszach|"
     r"Agencji Restrukturyzacji|Krajowym Ośrodku Wsparcia Rolnictwa|"
     r"izbach rolniczych|ubezpieczeniu społecznym rolników|powodz|susz"),
    ("infrastruktura", "Budownictwo, transport, gospodarka przestrzenna",
     r"Prawo budowlane|budowl|budow|planowaniu i zagospodarowaniu|nieruchomoś|"
     r"drog(ach|owy|owe)|ruchu drogowym|transporcie|kolej|"
     r"Prawo lotnicze|lotnic|morsk|Prawo geologiczne|Prawo geodezyjne|"
     r"żeglu|port(ach|y|ów)|autostrad|inwestycj|infrastruktur|"
     r"przewoz|pojazd|kierując|architekt|inżynier|"
     r"utrzymaniu czystości|wodociąg|zbiorowego zaopatrzenia"),
    ("energetyka", "Energetyka i surowce",
     r"energetyczn|energi|odnawialnych źródłach|zapasach ropy|"
     r"atomow|jądrow|rynku mocy|elektromobilności|paliw|gaz|"
     r"ciepłown|węgl|górnic|kopalin|surowc"),
    ("bezpieczenstwo", "Obronność, bezpieczeństwo, służby",
     r"obronie Ojczyzny|obron|wojsk|Policj|Straży Granicznej|"
     r"Straży Pożarnej|Agencji Bezpieczeństwa|Kontrwywiadu|Wywiadu|"
     r"Centralnym Biurze|Żandarmerii|zarządzaniu kryzysowym|stanie wojennym|"
     r"stanie wyjątkowym|stanie klęski|informacji niejawnych|broni|"
     r"materiałach wybuchowych|imprezach masowych|Służbie Ochrony Państwa|"
     r"Siłach Zbrojnych|Sił Zbrojnych|żołnierz|służbie funkcjonariuszy|"
     r"bezpieczeństw|ochronie osób i mienia|Sojuszu|NATO|obrony cywilnej|strażach pożarnych|straży pożarn|"
     r"zakwaterowaniu|weteranach działań"),
    ("cyfryzacja", "Cyfryzacja, media, telekomunikacja, dane",
     r"komunikacji elektronicznej|telekomunikac|informatyzacj|"
     r"danych osobowych|drogą elektroniczną|elektronicz|"
     r"radiofonii i telewizji|Prawo prasowe|pras|usługach zaufania|"
     r"cyberbezpieczeństwa|doręczeniach|cyfr|teleinformatyczn|"
     r"sztucznej inteligencji|usługach cyfrowych"),
    ("kultura", "Kultura, dziedzictwo, sport, wyznania",
     r"prawie autorskim|autorsk|własności przemysłowej|zabytk|muze|bibliotek|"
     r"działalności kulturalnej|kinematografi|sport|kultur|"
     r"stosunku Państwa do|wolności sumienia|Instytucie Pamięci|"
     r"grobach|cmentarz|miejscach pamięci|kombatanck|"
     r"Polonii|dziedzictw|turysty|upamiętnieniu|Święt[aoe] Narodow|Języka Polskiego|martyrolog|męczeństwa"),
    ("prawa-czlowieka", "Prawa człowieka, cudzoziemcy, równe traktowanie",
     r"cudzoziemc|udzielaniu ochrony|repatriacj|mniejszościach narodowych|"
     r"równym traktowaniu|przemocy|Karcie Polaka|uchodź|migracj|"
     r"stowarzysz|zgromadz|fundacj|pożytku publicznego|wolontari|"
     r"obywatel Ukrainy|pomocy obywatelom"),
]

SLUG_MAP = {slug: nazwa for slug, nazwa, _ in DZIEDZINY}
SLUG_MAP["inne"] = "Pozostałe / niesklasyfikowane"

KODEKSY = [
    "Kodeks cywilny", "Kodeks postępowania cywilnego", "Kodeks karny",
    "Kodeks postępowania karnego", "Kodeks karny wykonawczy", "Kodeks wykroczeń",
    "Kodeks postępowania w sprawach o wykroczenia", "Kodeks karny skarbowy",
    "Kodeks pracy", "Kodeks rodzinny i opiekuńczy", "Kodeks spółek handlowych",
    "Kodeks postępowania administracyjnego", "Kodeks wyborczy", "Kodeks morski",
    "Ordynacja podatkowa", "Prawo o postępowaniu przed sądami administracyjnymi",
]


def isap_url(address):
    return f"https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id={address}"


def eli_url(eli):
    return f"https://api.sejm.gov.pl/eli/acts/{eli}"


def tekst_url(eli):
    return f"https://api.sejm.gov.pl/eli/acts/{eli}/text.pdf"


def klasyfikuj(tytul):
    for slug, _, wzor in DZIEDZINY:
        if re.search(wzor, tytul, re.IGNORECASE):
            return slug
    return "inne"


def jest_nowelizacja(tytul):
    return bool(re.search(r"o zmianie (niekt[óo]rych )?ustaw|zmieniaj[ąa]ca ustaw[ęe]|o zmianie przepis[óo]w|Przepisy wprowadzaj[ąa]ce", tytul, re.IGNORECASE))


def krotki_tytul(tytul):
    """Ucina prefiks 'Ustawa z dnia ... r.' zostawiając przedmiot regulacji."""
    t = re.sub(r"^Ustawa\s+z\s+dnia\s+\d{1,2}\s+\S+\s+\d{4}\s*r\.\s*", "", tytul)
    return t.strip() or tytul


def wczytaj():
    akty = []
    for f in sorted(glob.glob(os.path.join(RAW, "*.json"))):
        with open(f, encoding="utf-8") as fh:
            for it in json.load(fh).get("items", []):
                akty.append(it)
    return akty


def main():
    if not os.path.isdir(RAW):
        raise SystemExit("Brak data/raw_du — uruchom najpierw tools/pobierz_ustawy.py")

    akty = wczytaj()
    ustawy = [a for a in akty
              if a.get("type") == "Ustawa" and a.get("status") in W_MOCY]
    ustawy.sort(key=lambda a: (a.get("year", 0), a.get("pos", 0)))

    for u in ustawy:
        u["_slug"] = klasyfikuj(u.get("title", ""))
        u["_nowelizacja"] = jest_nowelizacja(u.get("title", ""))

    merytoryczne = [u for u in ustawy if not u["_nowelizacja"]]
    nowelizacje = [u for u in ustawy if u["_nowelizacja"]]

    os.makedirs(os.path.join(OUT, "dziedziny"), exist_ok=True)

    # --- CSV: pełna tabela ---
    with open(os.path.join(OUT, "ustawy.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["eli", "dziennik", "rok", "pozycja", "tytul", "typ_aktu",
                    "status", "dziedzina", "nowelizacja", "data_ogloszenia",
                    "link_isap", "link_eli_json", "link_tekst_pdf"])
        for u in ustawy:
            w.writerow([
                u.get("ELI", ""), u.get("displayAddress", ""), u.get("year", ""),
                u.get("pos", ""), u.get("title", ""), u.get("type", ""),
                u.get("status", ""), SLUG_MAP[u["_slug"]],
                "tak" if u["_nowelizacja"] else "nie",
                u.get("announcementDate", ""),
                isap_url(u.get("address", "")), eli_url(u.get("ELI", "")),
                tekst_url(u.get("ELI", "")),
            ])

    # --- pliki dziedzinowe ---
    wg_dziedzin = defaultdict(list)
    for u in merytoryczne:
        wg_dziedzin[u["_slug"]].append(u)

    licznik_now = Counter(u["_slug"] for u in nowelizacje)

    for slug, nazwa in SLUG_MAP.items():
        lista = wg_dziedzin.get(slug, [])
        if not lista:
            continue
        lines = [
            f"# {nazwa}",
            "",
            f"Ustawy merytoryczne pozostające w mocy: **{len(lista)}** "
            f"(plus **{licznik_now.get(slug, 0)}** obowiązujących ustaw nowelizujących "
            "w tej dziedzinie).",
            "",
            "Dane wygenerowane automatycznie z API ELI Kancelarii Sejmu. "
            "Nie edytuj tego pliku ręcznie — popraw `tools/generuj_mape.py` i przegeneruj.",
            "",
            "| Rok | Publikator | Tytuł | ISAP | Tekst |",
            "|---|---|---|---|---|",
        ]
        for u in lista:
            tyt = krotki_tytul(u.get("title", "")).replace("|", "\\|")
            lines.append(
                f"| {u.get('year')} | {u.get('displayAddress','')} | {tyt} | "
                f"[ISAP]({isap_url(u.get('address',''))}) | "
                f"[PDF]({tekst_url(u.get('ELI',''))}) |"
            )
        lines += ["", "---", "",
                  "[⬅ Powrót do mapy prawa](../MAPA-PRAWA.md)"]
        with open(os.path.join(OUT, "dziedziny", f"{slug}.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")

    # --- statystyki ---
    wszystkie_du = len(akty)
    w_mocy_wsz = len([a for a in akty if a.get("status") in W_MOCY])
    rozp_w_mocy = len([a for a in akty
                       if a.get("type") == "Rozporządzenie" and a.get("status") in W_MOCY])
    lata = Counter(a.get("year") for a in akty)
    stat = {
        "zrodlo": "API ELI Kancelarii Sejmu (api.sejm.gov.pl/eli)",
        "wszystkie_pozycje_dziennika_ustaw": wszystkie_du,
        "akty_w_mocy": w_mocy_wsz,
        "ustawy_w_mocy": len(ustawy),
        "ustawy_merytoryczne_w_mocy": len(merytoryczne),
        "ustawy_nowelizujace_w_mocy": len(nowelizacje),
        "rozporzadzenia_w_mocy": rozp_w_mocy,
        "pozycje_dziennika_ustaw_2024": lata.get(2024, 0),
        "pozycje_dziennika_ustaw_2025": lata.get(2025, 0),
        "dziedziny": {SLUG_MAP[s]: len(v) for s, v in sorted(wg_dziedzin.items())},
    }
    with open(os.path.join(OUT, "statystyki.json"), "w", encoding="utf-8") as fh:
        json.dump(stat, fh, ensure_ascii=False, indent=2)

    # --- indeks główny ---
    idx = [
        "# Mapa polskiego prawa",
        "",
        "Kompletny, generowany maszynowo wykaz **wszystkich ustaw pozostających w mocy** "
        "wraz z odnośnikami do ISAP i do tekstów urzędowych.",
        "",
        "> Nie edytuj plików w tym katalogu ręcznie. Powstają ze skryptów "
        "`tools/pobierz_ustawy.py` i `tools/generuj_mape.py`, odpytujących "
        "[API ELI Kancelarii Sejmu](https://api.sejm.gov.pl/eli).",
        "",
        f"**Stan danych:** {wszystkie_du} pozycji Dziennika Ustaw z lat 1918–{max(l for l in lata if l)}.",
        "",
        "## Skala problemu w liczbach",
        "",
        "| Wielkość | Liczba |",
        "|---|---|",
        f"| Wszystkie pozycje ogłoszone w Dz.U. od 1918 r. | **{wszystkie_du:,}** |".replace(",", " "),
        f"| Akty pozostające w mocy (wszystkie rodzaje) | **{w_mocy_wsz:,}** |".replace(",", " "),
        f"| Ustawy pozostające w mocy | **{len(ustawy):,}** |".replace(",", " "),
        f"| → w tym ustawy merytoryczne | **{len(merytoryczne):,}** |".replace(",", " "),
        f"| → w tym same ustawy nowelizujące | **{len(nowelizacje):,}** |".replace(",", " "),
        f"| Rozporządzenia pozostające w mocy | **{rozp_w_mocy:,}** |".replace(",", " "),
        "",
        f"Na każdą ustawę merytoryczną przypada średnio "
        f"**{len(nowelizacje)/max(len(merytoryczne),1):.1f}** obowiązującej ustawy nowelizującej. "
        "Ten jeden wskaźnik streszcza chorobę polskiej legislacji: prawa nie pisze się od nowa, "
        "tylko dokleja do istniejącego, aż przestaje być czytelne dla kogokolwiek.",
        "",
        "## Punkt wyjścia — obowiązująca Konstytucja",
        "",
        "| Akt | Publikator | ISAP |",
        "|---|---|---|",
        "| Konstytucja Rzeczypospolitej Polskiej z dnia 2 kwietnia 1997 r. | Dz.U. 1997 nr 78 poz. 483 | "
        "[ISAP](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU19970780483) |",
        "",
        "## Kodeksy",
        "",
        "| Kodeks | Publikator | ISAP |",
        "|---|---|---|",
    ]

    for nazwa_k in KODEKSY:
        traf = [u for u in merytoryczne if nazwa_k.lower() in u.get("title", "").lower()]
        if traf:
            u = traf[0]
            idx.append(f"| {nazwa_k} | {u.get('displayAddress','')} | "
                       f"[ISAP]({isap_url(u.get('address',''))}) |")
        else:
            idx.append(f"| {nazwa_k} | _nie odnaleziono w wykazie_ | |")

    idx += [
        "",
        "## Dziedziny",
        "",
        "| Dziedzina | Ustawy merytoryczne | Nowelizacje |",
        "|---|---:|---:|",
    ]
    for slug, lista in sorted(wg_dziedzin.items(), key=lambda kv: -len(kv[1])):
        idx.append(f"| [{SLUG_MAP[slug]}](dziedziny/{slug}.md) | {len(lista)} "
                   f"| {licznik_now.get(slug, 0)} |")

    idx += [
        "",
        "## Pliki",
        "",
        "- [`ustawy.csv`](ustawy.csv) — pełna tabela wszystkich obowiązujących ustaw "
        "(ELI, publikator, tytuł, dziedzina, linki). Do arkusza, do skryptu, do czego chcesz.",
        "- [`statystyki.json`](statystyki.json) — liczby użyte w [rejestrze problemów](../REJESTR-PROBLEMOW.md).",
        "- [`dziedziny/`](dziedziny) — wykazy tematyczne.",
        "",
        "## Jak odświeżyć",
        "",
        "```bash",
        "python3 tools/pobierz_ustawy.py   # pobiera Dz.U. 1918-dziś (~2 min)",
        "python3 tools/generuj_mape.py     # przelicza mapę i statystyki",
        "```",
        "",
        "## Zastrzeżenie",
        "",
        "Klasyfikacja do dziedzin jest heurystyczna — opiera się na wzorcach w tytule aktu. "
        "Akt trafiający do złej szuflady to **błąd do zgłoszenia**: otwórz issue z etykietą "
        "`mapa-prawa` albo popraw wzorzec w `tools/generuj_mape.py`. Statusy pochodzą "
        "z ISAP i bywają opóźnione względem stanu faktycznego.",
    ]

    with open(os.path.join(OUT, "MAPA-PRAWA.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(idx) + "\n")

    print(f"ustawy w mocy: {len(ustawy)} "
          f"(merytoryczne {len(merytoryczne)}, nowelizacje {len(nowelizacje)})")
    print(f"dziedzin: {len(wg_dziedzin)}")
    print(f"niesklasyfikowane: {len(wg_dziedzin.get('inne', []))}")


if __name__ == "__main__":
    main()
