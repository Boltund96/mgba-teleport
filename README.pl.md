# Lokalizator i teleporter dla Pokémon GBA

Małe narzędzie do gry **Pokémon FireRed (US v1.0)** uruchomionej w emulatorze **mGBA**. Pokazuje, gdzie znajduje się gracz (nazwa mapy i współrzędne X/Y), pozwala zapisywać nazwane lokacje i teleportować postać do dowolnej zapisanej lokacji albo na dowolną mapę w grze.

Składa się z dwóch części:

- `pokeserver.lua` – skrypt uruchamiany w mGBA, który udostępnia pamięć gry przez lokalne gniazdo TCP.
- `lokalizator.py` – osobna aplikacja okienkowa (Python + tkinter) łącząca się ze skryptem.

[English version](README.md)

## Funkcje

- Pozycja gracza na żywo: nazwa mapy, grupa i numer mapy, X oraz Y.
- Nazwane lokacje zapisywane w pliku `lokacje.json` (zostają po zamknięciu programu).
- Teleport jednym kliknięciem (przycisk albo dwuklik na liście).
- Teleport ręczny z przeszukiwalną listą wszystkich 425 map FireRed/LeafGreen.
- Prawdziwy warp: gra sama przeładowuje mapę, kamerę i sprite'y, więc teleport działa też między różnymi mapami.

## Wymagania

- **mGBA 0.10 lub nowszy** (starsze wersje nie mają skryptów Lua).
- **Python 3** z tkinter (dołączony do standardowego instalatora na Windowsie; dodatkowe pakiety nie są potrzebne).
- Legalnie zdobyty ROM **Pokémon FireRed (USA, Europe) v1.0** (kod gry `BPRE`, CRC32 `dd88761c`).

## Instalacja i użycie

1. Uruchom mGBA i wczytaj ROM FireRed.
2. Wybierz **Tools → Scripting**, następnie **File → Load script** i wskaż `pokeserver.lua`. W konsoli skryptów powinien pojawić się komunikat `pokeserver nasłuchuje na porcie 8888`.
3. Uruchom aplikację:
   ```
   python lokalizator.py
   ```
   (jeśli `python` nie działa na Windowsie, użyj `py lokalizator.py`).
4. Kliknij **Połącz**. Status zmieni się na „Połączono”, a w oknie pojawi się Twoja pozycja.

Dalej:

- **Zapis lokacji:** stań w wybranym miejscu, wpisz nazwę i kliknij **Zapisz tutaj** (albo naciśnij Enter).
- **Teleport do zapisanej lokacji:** zaznacz ją i kliknij **Teleportuj** albo kliknij ją dwukrotnie.
- **Usunięcie lokacji:** zaznacz ją i kliknij **Usuń**.
- **Teleport na dowolną mapę:** wybierz mapę z rozwijanej listy (wpisz fragment nazwy, aby przefiltrować), popraw X i Y, kliknij **Teleportuj**.

## Wskazówki i bezpieczeństwo

- **Zrób save state przed teleportem** (w mGBA domyślnie Shift+F1).
- Teleportuj się tylko w normalnym trybie chodzenia, nie w menu, rozmowie ani walce.
- Jeśli aplikacja pokazuje „Rozłączono”, wczytaj skrypt w mGBA od nowa (zamknij okno skryptów i załaduj plik jeszcze raz), a potem kliknij Połącz.
- Nie ładuj skryptu drugi raz bez zamknięcia pierwszego, bo port będzie zajęty.
- Teleport na nieprawidłowy indeks mapy zawiesza grę, dlatego wybieraj mapy z listy.
- Mapy nieużywane i prototypowe (Union Room, Colosseum, „Prototype Sevii Isle” itd.) mogą zachowywać się nieprzewidywalnie.

## Jak to działa

Skrypt Lua otwiera serwer TCP pod adresem `127.0.0.1:8888` i obsługuje dwie komendy tekstowe (jedna linia = jedna komenda):

| Komenda | Odpowiedź | Opis |
|---|---|---|
| `GET` | `POS <grupa> <mapa> <x> <y>` | Odczyt aktualnej pozycji z SaveBlock1 |
| `WARP <grupa> <mapa> <x> <y>` | `OK` | Teleport gracza |

Warp zapisuje cel (pozycję i mapę) do `SaveBlock1`, a następnie ustawia `gMain.callback2` na funkcję gry `CB2_LoadMap`, dzięki czemu gra ładuje docelową mapę tak, jak po zwykłym warpie.

### Adresy pamięci (FireRed US v1.0)

| Symbol | Adres |
|---|---|
| `gSaveBlock1Ptr` | `0x03005008` |
| `gMain` (`callback2` pod +4) | `0x030030F0` |
| `gFieldCallback` | `0x03005020` |
| `CB2_LoadMap` (Thumb) | `0x0805671D` |

Inne wersje i gry (FireRed v1.1, LeafGreen, Emerald, inne języki) mają inne adresy. Aby dostosować narzędzie, zmień stałe na początku `pokeserver.lua` na podstawie plików symboli z projektów dekompilacji [pokefirered](https://github.com/pret/pokefirered) / [pokeemerald](https://github.com/pret/pokeemerald). Tabela nazw map w `lokalizator.py` dotyczy wyłącznie FireRed/LeafGreen.

## Ograniczenia

- Przetestowane tylko na FireRed US v1.0 (patrz wymagania).
- Teleport zmienia wyłącznie lokalizację gracza. Nie ustawia flag fabuły, więc zdarzenia skryptowe na mapie mogą działać tak, jakbyś nie doszedł tam w historii.
- Lista nazw map pochodzi ze społecznościowego zestawienia i może zawierać drobne nieścisłości w nazwach.

## Pliki

| Plik | Przeznaczenie |
|---|---|
| `pokeserver.lua` | Skrypt mGBA (serwer TCP, odczyt pozycji, warp) |
| `lokalizator.py` | Aplikacja okienkowa (klient GUI) |
| `lokacje.json` | Tworzony automatycznie; Twoje zapisane lokacje |

Warto dodać `lokacje.json` do `.gitignore`.

## Podziękowania

- [mGBA](https://mgba.io/) i jego API skryptowe Lua.
- Projekty dekompilacji [pret](https://github.com/pret) oraz tablice symboli Complete Fire Red Upgrade, użyte do weryfikacji adresów pamięci.
- Społecznościowa lista map FireRed/LeafGreen, z której pochodzą nazwy map.

## Zastrzeżenie

To nieoficjalny projekt fanowski, niepowiązany z Nintendo, Game Freak, The Pokémon Company ani projektem mGBA. Pokémon i powiązane nazwy są znakami towarowymi ich właścicieli. Repozytorium nie zawiera ROM-ów ani chronionych danych gry; musisz użyć własnej, legalnie zdobytej kopii.

## Licencja

Przed publikacją dodaj wybraną licencję (na przykład MIT).
