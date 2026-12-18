# RegexReplace Pro: instrukcja obsługi

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · **Polski** · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

Ta instrukcja krok po kroku wyjaśnia, jak korzystać z programu. Przyciski i menu mają nazwy, jakie program
wyświetla w tym języku. Listę funkcji, pliki do pobrania i budowanie ze źródeł opisuje [README](../README.md).

## Spis treści

1. [Instalacja i uruchomienie](#s1)
2. [Okno główne](#s2)
3. [Pierwsze wyszukiwanie](#s3)
4. [Opcje wyszukiwania](#s4)
5. [Wybór plików](#s5)
6. [Czytanie wyników](#s6)
7. [Zamiana](#s7)
8. [Cofanie i kopie zapasowe](#s8)
9. [Wyrażenia regularne](#s9)
10. [Wielokrotna zamiana](#s10)
11. [Edycja plików](#s11)
12. [Zapisane wyszukiwania i historia](#s12)
13. [Eksport wyników](#s13)
14. [Ustawienia](#s14)
15. [Wiersz poleceń](#s15)
16. [Skróty klawiszowe](#s16)
17. [Pytania i problemy](#s17)

---

<a name="s1"></a>

## 1. Instalacja i uruchomienie

Pobierz plik dla swojego systemu ze strony
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, instalator** (`…-setup.exe`): uruchom go, wybierz język oraz instalację tylko dla siebie (bez hasła
  administratora) lub dla wszystkich użytkowników. Możesz dodać ikonę na pulpicie.
- **Windows, wersja przenośna** (`…-windows-x64.zip`): rozpakuj ją w dowolnym miejscu, nawet na pendrivie, i uruchom
  `RegexReplacePro.exe`. Ustawienia są zapisywane w `settings.dat`, obok programu.
- **Linux**: nadaj plikowi `.AppImage` prawo wykonywania (`chmod +x`) i kliknij go dwukrotnie.
- **macOS**: otwórz `.dmg` i przeciągnij aplikację do *Aplikacji*. Za pierwszym razem kliknij prawym przyciskiem i
  wybierz *Otwórz*.

W systemie Windows program jest podpisany osobistym certyfikatem, więc Windows może zgłosić *nieznanego wydawcę*.
Jeśli pojawi się SmartScreen, kliknij *Więcej informacji → Uruchom mimo to*.

Język programu można zmienić w dowolnej chwili w *Widok → Język*.

**Wyszukiwanie z Eksploratora plików (Windows).** W *Narzędzia → Ustawienia → Ogólne* zaznacz
*Menu Eksploratora*. Potem możesz kliknąć prawym przyciskiem dowolny folder i wybrać
*Szukaj tutaj w RegexReplace Pro*.

**Aktualizacje.** Program informuje, gdy pojawi się nowa wersja: zobacz [rozdział 14](#s14).

<a name="s2"></a>

## 2. Okno główne

![Okno główne](screenshots/main.png)

Od góry do dołu:

| Element | Do czego służy |
|---|---|
| **Znajdź** | Tekst lub wyrażenie regularne do wyszukania. |
| **Zamień** | Tekst zastępujący. Zostaw puste, aby usunąć znalezione fragmenty. |
| **W folderze** | Folder do przeszukania. Wpisz go, wybierz przez *Przeglądaj* albo przeciągnij na pole folder z Eksploratora. |
| **Pliki** | Maski plików: które pliki przeszukać, np. `*.py;*.js`. Puste oznacza wszystkie pliki. |
| **Wyklucz** | Foldery do pominięcia, np. `.git;node_modules`. |
| Przyciski opcji | *Ignoruj wielkość liter*, *Całe słowo*, *Regex*, *Kropka = wszystko*, *Podfoldery*, *Archiwa*, *Office*, *PDF* (zob. [rozdział 4](#s4)). |
| **Szukaj**, **Zamień wszystko**, **Zamień w zaznaczonych** | Trzy główne polecenia. |
| Lista wyników (po lewej) | Każdy znaleziony plik, a pod nim znalezione wiersze. |
| **Filtruj wyniki** | Pole nad listą, które ukrywa nieinteresujące wyniki. |
| Podgląd (po prawej) | Wybrany plik z numerami wierszy i wyróżnionymi trafieniami. |
| Pasek stanu (na dole) | Postęp, czas, liczba plików i trafień, przycisk *Zatrzymaj*. |

Obok pól są małe przyciski:

- **zegar**: ostatnie wpisy w tym polu;
- **gwiazdka**: *Zapisane wyszukiwania* ([rozdział 12](#s12));
- **.\*?**: *Pomoc dla regex* ([rozdział 9](#s9));
- **A→B**: *Wielokrotna zamiana* ([rozdział 10](#s10));
- **Filtry**: tylko pliki o określonej dacie lub rozmiarze ([rozdział 5](#s5)).

Linię między wynikami a podglądem można przeciągać, aby zmienić ich rozmiar. **F4** ukrywa lub pokazuje podgląd
(*Widok → Panel podglądu*).

<a name="s3"></a>

## 3. Pierwsze wyszukiwanie

1. W polu **Znajdź** wpisz szukane słowo, np. `TODO`.
2. W polu **W folderze** wybierz folder swojego projektu.
3. W polu **Pliki** wpisz `*.txt` (lub zostaw puste, aby przeszukać wszystkie pliki).
4. Naciśnij **Enter** lub kliknij **Szukaj**.

Wyniki pojawiają się już w trakcie wyszukiwania. **Esc** (lub *Zatrzymaj*) je zatrzymuje. Kliknij wiersz po lewej, a
podgląd po prawej pokaże go w pliku; **F3** i **Shift+F3** przechodzą do następnego i poprzedniego trafienia.

*Szukaj* nigdy niczego nie zmienia: możesz wyszukiwać dowolnie wiele razy bez ryzyka.

<a name="s4"></a>

## 4. Opcje wyszukiwania

| Opcja | Znaczenie |
|---|---|
| **Ignoruj wielkość liter** | `Nazwa`, `nazwa` i `NAZWA` są takie same. |
| **Całe słowo** | Znajduje `cat`, ale nie `category`. Tylko przy wyszukiwaniu zwykłego tekstu; w wyrażeniu regularnym użyj `\b`. |
| **Regex** | *Znajdź* jest wyrażeniem regularnym (składnia Pythona), a nie zwykłym tekstem. |
| **Kropka = wszystko** | Z *Regex* kropka `.` pasuje także do końca wiersza, więc trafienie może obejmować kilka wierszy. |
| **Podfoldery** | Przeszukuje także foldery wewnątrz wybranego folderu. |
| **Archiwa** | Przeszukuje także `.zip`, `.tar`, `.tar.gz`, `.tgz` i `.tar.bz2` i może w nich zamieniać. |
| **Office** | Przeszukuje także dokumenty Word, Excel, PowerPoint i LibreOffice. **Tylko wyszukiwanie.** |
| **PDF** | Przeszukuje także pliki PDF. **Tylko wyszukiwanie.** |

Dokumenty *Office* i *PDF* są przeszukiwane nawet wtedy, gdy nie ma ich w masce plików, ale **nigdy nie są
modyfikowane**: zamiana je pomija, a program o tym informuje.

<a name="s5"></a>

## 5. Wybór plików

**Maski plików** (*Pliki*). Jeden lub więcej wzorców rozdzielonych `;`, stosowanych do nazwy pliku:

| Maska | Przeszukiwane pliki |
|---|---|
| *(puste)* | wszystkie pliki |
| `*.py` | pliki Pythona |
| `*.html;*.css;*.js` | strony WWW, style i skrypty |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` to jeden znak) |

**Wyklucz.** Nazwy folderów do pominięcia, rozdzielone `;`, z dozwolonymi `*` i `?`. Domyślnie pomijane są
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` i `.vs`.

Przycisk **Filtry**:

- **Zmienione w ciągu ostatnich (dni)**: tylko nowsze pliki;
- **Rozmiar minimalny / Rozmiar maksymalny**: tylko pliki o określonym rozmiarze;
- **Pomiń to, co wyklucza .gitignore**: dla programistów, uwzględnia pliki `.gitignore` projektu.
- **Plik zawiera też / Plik nie zawiera**: szuka tylko w plikach, które zawierają także inny tekst albo go nie zawierają; w archiwach dotyczy to każdego pliku w środku.

Filtry pozostają aktywne, dopóki ich nie wyczyścisz (*Resetuj*). Gdy wykluczają pliki, przycisk *Filtry* jest
wyróżniony, więc zawsze wiesz, że są włączone.

<a name="s6"></a>

## 6. Czytanie wyników

Każdy plik na liście pokazuje liczbę trafień; rozwiń go, aby zobaczyć wiersze. Podsumowanie nad listą podaje sumy.

**Podgląd** pokazuje cały plik z numerami wierszy, kodowaniem i rodzajem końców wiersza, a każde trafienie jest
wyróżnione. Gdy pole *Zamień* jest wypełnione, ramka pod podglądem pokazuje wybrany wiersz przed (−) i po (+)
zmianie, dzięki czemu sprawdzisz wynik, zanim jakikolwiek plik zostanie zmieniony.

**Filtruj wyniki** (pole nad listą, **Ctrl+Shift+F**). Podczas pisania widoczne zostają tylko pliki i wiersze,
które zawierają ten tekst:

- sprawdza ścieżkę pliku i tekst wierszy wyników;
- nie rozróżnia wielkości liter i traktuje tekst dosłownie (bez wyrażeń regularnych: `.py` oznacza ".py");
- gdy pasuje nazwa pliku, wszystkie jego wiersze pozostają widoczne;
- **×** w polu lub usunięcie tekstu znów pokazuje wszystko.

Przykłady: przy tysiącach wyników wpisz `\test\`, aby zobaczyć tylko pliki w folderach *test*, albo `import`, aby
zobaczyć tylko wiersze zawierające "import".

> **Ważne.** Filtr zmienia tylko to, **co widzisz**. Nie zmienia tego, co zostanie zamienione: *Zamień wszystko*
> zamienia we wszystkich znalezionych plikach, a *Zamień w zaznaczonych* we wszystkich zaznaczonych plikach, także
> w tych ukrytych przez filtr. Aby pominąć plik, odznacz go i użyj *Zamień w zaznaczonych*.

**Menu kontekstowe** listy: *Otwórz w edytorze*, *Kopiuj wiersze*, *Kopiuj ścieżkę pliku*, *Zaznacz wybrane*,
*Odznacz wybrane*, *Zaznacz wszystko*, *Odznacz wszystko*, *Rozwiń wszystko*, *Zwiń wszystko*.

**Bardzo duże wyniki.** Na liście jest co najwyżej 300 wierszy na plik i 100 000 wierszy łącznie; powyżej tej
liczby trafienia są tylko liczone (podsumowanie o tym informuje). Zamiany i raporty zawsze obejmują wszystkie
trafienia.

<a name="s7"></a>

## 7. Zamiana

Są dwa sposoby:

- **Zamień wszystko** (Ctrl+Shift+R): wyszukuje ponownie i zamienia **we wszystkich znalezionych plikach**,
  zaznaczonych lub nie.
- **Zamień w zaznaczonych**: zamienia tylko to, co zaznaczono w wynikach. Każdy plik i każdy wiersz ma własne pole
  wyboru: odznacz to, co ma pozostać bez zmian. **Spacja** zaznacza lub odznacza wybrane wiersze.

**Podgląd zamiany.** Zanim cokolwiek zostanie zapisane, okno pokazuje zmiany plik po pliku. Korzystają z niego
*Zamień wszystko*, *Zamień w zaznaczonych* i *Wielokrotna zamiana*; *Zamień wszystko* najpierw wyszukuje. W każdym
pliku widzisz każdy wiersz taki, jaki jest teraz (−, dopasowanie na czerwono), i taki, jaki będzie (+, zamiana na
zielono). Nagłówek pokazuje ścieżkę, numer pliku spośród wszystkich i ile plików jest już zatwierdzonych; okno mówi
też, czy zostaną zrobione kopie zapasowe.

- **Zamień w tym pliku** (Enter): zatwierdza ten plik i pokazuje następny;
- **Pomiń ten plik**: pozostawia ten plik bez zmian;
- **Zamień we wszystkich pozostałych plikach**: zatwierdza ten plik i wszystkie następne;
- **Anuluj**: niczego nie zamienia. Jeśli niektóre pliki są już zatwierdzone, program najpierw pyta: *Zamień*
  (tylko w tych plikach), *Nie zamieniaj niczego* lub *Anuluj* (powrót do podglądu).

Nic nie jest zapisywane aż do końca. Dokumenty *Office* i *PDF* nie są pokazywane, bo nigdy nie są zmieniane.
Odznacz *Pokazuj ten podgląd przed każdą zamianą*, aby wyłączyć podgląd; włączysz go ponownie w
*Narzędzia → Ustawienia → Ogólne → Podgląd zamiany*. Bez podglądu program prosi tylko o potwierdzenie
i mówi, czy zostaną zrobione kopie zapasowe.

Zalecany sposób pracy:

1. wypełnij *Znajdź* i *Zamień* i kliknij **Szukaj**;
2. obejrzyj wyniki i ramkę przed/po pod podglądem;
3. odznacz to, co nie powinno się zmienić;
4. kliknij **Zamień wszystko** lub **Zamień w zaznaczonych** i sprawdź każdy plik w oknie podglądu.

Jeśli po wyszukiwaniu zmienisz *Znajdź* lub opcje, *Zamień w zaznaczonych* poprosi o ponowne wyszukanie, aby
nigdy nie zamienić czegoś innego niż zaznaczone. Plik zmieniony przez inny program po wyszukiwaniu pozostaje
nietknięty.

Pliki są zapisywane w oryginalnym kodowaniu i z oryginalnymi końcami wierszy (Windows lub Unix).

<a name="s8"></a>

## 8. Cofanie i kopie zapasowe

- **Cofnij** (Ctrl+Z lub *Szukaj → Cofnij ostatnią zamianę*) przywraca pliki zmienione przez ostatnią zamianę.
- **Historia zamian** (Ctrl+Shift+Z): Tutaj przechowywane są oryginały plików zmienionych przez ostatnie zamiany: można je przywrócić także po zamknięciu programu. Jeśli niektóre pliki zostały później zmienione, program ostrzega i można je zostawić bez zmian. Liczbę przechowywanych zamian ustawia się w *Narzędzia → Ustawienia → Ogólne → Historia zamian*.
- **Kopie zapasowe**: w *Narzędzia → Ustawienia → Ogólne → Folder kopii zapasowych* wybierz folder. Każdy plik jest
  tam kopiowany, ze strukturą folderów, zanim zostanie zmieniony. Te kopie pozostają po zamknięciu programu.

Przy ważnej pracy ustaw folder kopii zapasowych lub używaj systemu kontroli wersji, np. Git.

<a name="s9"></a>

## 9. Wyrażenia regularne

Włącz **Regex**, aby używać wyrażeń regularnych (składnia `re` Pythona). Kilka przykładów:

| Wyrażenie | Znajduje |
|---|---|
| `colou?r` | `color` i `colour` |
| `\d+` | jedną lub więcej cyfr |
| `\bv\d+\.\d+` | wersje typu `v1.2`, `v10.0` |
| `^\s*#` | wiersze zaczynające się od `#` (komentarze) |
| `\w+@\w+\.\w+` | proste adresy e-mail |
| `(\d{2})/(\d{2})/(\d{4})` | daty typu `31/12/2026`, z trzema grupami |

**Zamiana z grupami.** W polu *Zamień* `\1` oznacza **całe trafienie**, a `\2`, `\3`, … to grupy w nawiasach
Twojego wyrażenia, po kolei. Przykład: aby zmienić `31/12/2026` na `2026-12-31`:

- Znajdź: `(\d{2})/(\d{2})/(\d{4})`
- Zamień: `\4-\3-\2`

`\n` w zamianie to nowy wiersz. Bez *Regex* tekst zamiany jest używany dokładnie tak, jak go wpisano.

| Zamień | |
|---|---|
| `\U` | odtąd do \E: wielkie litery |
| `\L` | odtąd do \E: małe litery |
| `\E` | koniec \U lub \L |
| `\u` | następna litera wielka |
| `\l` | następna litera mała |
| `\i` | licznik: 1, 2, 3… (w każdym pliku od nowa) |
| `\i{001}` | licznik z zerami na początku: 001, 002 |
| `\i{10,5}` | licznik od 10, co 5 |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Pomoc dla regex** (**F2** lub przycisk *.\*?*). Objaśnia wyrażenie kawałek po kawałku, pozwala wypróbować je na
własnym tekście i pokazuje wynik zamiany, zanim jakikolwiek plik zostanie zmieniony. Po lewej są gotowe wzorce dla
adresów e-mail, adresów URL, dat, liczb i innych.

![Pomocnik wyrażeń regularnych](screenshots/regex-helper.png)

**Samouczek wyrażeń regularnych** (**F1**, *Pomoc → Samouczek wyrażeń regularnych*). Jedenaście krótkich lekcji, od podstaw po zamiany z
grupami. Każdy przykład otwiera się w pomocniku jednym kliknięciem.

<a name="s10"></a>

## 10. Wielokrotna zamiana

Przycisk **A→B** (lub **Ctrl+M**): *Wielokrotna zamiana*. Lista par szukaj → zamień, stosowanych razem w jednym
przebiegu.

- Każdy wiersz ma własne opcje *Regex*, *Ignoruj wielkość liter* i *Całe słowo*.
- Wszystkie wiersze działają na oryginalnym tekście, więc `A→B` i `B→A` naprawdę zamieniają dwa słowa miejscami.
- Gdy dwa wiersze znajdują nakładający się tekst, wygrywa ten, który zaczyna się wcześniej, potem dłuższy.
- Można wkleić wiersze z Excela albo importować i eksportować listę jako CSV (*Importuj*, *Eksportuj*).
- **Szukaj** pokazuje, co by się zmieniło; **Zamień wszystko** stosuje listę.

Przykład: przetłumaczenie trzech etykiet na całej stronie WWW naraz:

| Znajdź | Zamień |
|---|---|
| `Home` | `Strona główna` |
| `Contact us` | `Kontakt` |
| `Search` | `Szukaj` |

<a name="s11"></a>

## 11. Edycja plików

- **Dwukrotne kliknięcie wiersza wyników**: plik otwiera się w Twoim edytorze w tym wierszu (Notepad++ przechodzi
  do niego od razu). Edytor wybierzesz w *Narzędzia → Ustawienia → Ogólne → Zewnętrzny edytor*; bez niego
  używany jest domyślny edytor tekstu.
- **Dwukrotne kliknięcie w podglądzie** (lub *Edytuj tutaj*): otwiera się szybki edytor z 30 wierszami wokół
  klikniętego wiersza. **Ctrl+S** zapisuje, **Esc** zamyka. Zachowuje kodowanie i końce wierszy pliku i nie zmienia
  pliku, jeśli w międzyczasie zmienił go inny program.

<a name="s12"></a>

## 12. Zapisane wyszukiwania i historia

**Zapisane wyszukiwania** (przycisk gwiazdki, **Ctrl+S**, aby zapisać, **Ctrl+O**, aby otworzyć). Przechowują szukany
tekst, zamianę, folder, maski, opcje i filtry pod wybraną nazwą. Otwarcie wypełnia pola bez uruchamiania
wyszukiwania, więc najpierw możesz je sprawdzić.

**Historia.** Każde pole pamięta ostatnie wpisy (do 100). Kliknij przycisk zegara, aby je zobaczyć, lub zacznij
pisać, aby dostać podpowiedzi. W *Narzędzia → Historia* (**Ctrl+H**) możesz je edytować, zmieniać kolejność,
usuwać lub czyścić.

<a name="s13"></a>

## 13. Eksport wyników

*Plik → Eksportuj wyniki* (**Ctrl+E**). Format zależy od wybranego rozszerzenia:

- **Excel** (`.xlsx`): trafienia wyróżnione i z filtrami, a także arkusze z plikami, ustawieniami wyszukiwania i
  ewentualnymi błędami;
- **HTML**: jedna strona dla każdej przeglądarki, z klikalnymi ścieżkami;
- **CSV**, **JSON** lub **tekst** dla innych programów.

Raport zawsze zawiera wszystkie trafienia, także te ponad 300 wierszy na plik pokazywanych na liście.

<a name="s14"></a>

## 14. Ustawienia

*Narzędzia → Ustawienia* (**Ctrl+,**). Każda zmiana działa od razu.

- **Ogólne**: *Zewnętrzny edytor*, *Folder kopii zapasowych*, *Historia zamian*, *Motyw*, *Język*, *Pamięć podręczna wyszukiwania*,
  *Procesy wyszukiwania*, *Menu Eksploratora*, *Aktualizacje*.
- **Kodowanie**: pliki są najpierw czytane jako UTF-8; jeśli to się nie uda, kodowanie jest wykrywane
  automatycznie albo program próbuje po kolei preferowanych kodowań. Zmieniaj je tylko wtedy, gdy niektóre pliki
  pokazują błędne znaki.
- **Historia**: listy wcześniejszych wpisów każdego pola.

**Motywy i języki.** *Widok → Motyw* oferuje ponad 70 jasnych i ciemnych motywów (najechanie pokazuje
podgląd); *Widok → Język* oferuje 47 języków. Oba mogą podążać za systemem Windows (*Jak w Windows*).

**Aktualizacje.** Przy uruchomieniu, najwyżej raz dziennie, program pyta GitHub, które wydanie (Release) jest
najnowsze; wysyła tylko nazwę i wersję programu, żadnych danych osobowych. Jeśli Release jest nowszy, komunikat
proponuje *Pobierz* (otwiera stronę Release w przeglądarce: nic nie jest pobierane ani instalowane
automatycznie), *Pomiń tę wersję* (koniec automatycznych powiadomień o tej wersji) i *Później*.
*Pomoc → Sprawdź aktualizacje* sprawdza od razu i zawsze podaje wynik. W
*Narzędzia → Ustawienia → Ogólne → Aktualizacje* opcja *Sprawdzaj aktualizacje przy uruchomieniu* włącza lub wyłącza
automatyczne sprawdzanie, a *Sprawdź teraz* sprawdza od razu.

**Przeniesienie na inny komputer.** *Narzędzia → Eksportuj ustawienia* zapisuje wszystko (historię, zapisane
wyszukiwania, opcje) w pliku; *Narzędzia → Importuj ustawienia* wczytuje go na drugim komputerze.

**Gdzie są ustawienia:** `%APPDATA%\RegexReplacePro` (Windows z instalatorem), obok programu (wersja przenośna),
`~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Narzędzia → Otwórz folder ustawień* otwiera ten folder.

<a name="s15"></a>

## 15. Wiersz poleceń

`rdr` używa tego samego mechanizmu co okno, do skryptów i zadań zaplanowanych. `rdr --help` wyświetla wszystkie
opcje.

    rdr "TODO" C:\projekt -m "*.py;*.js"                wyszukiwanie
    rdr -E "\bv\d+\.\d+" . -o wersje.xlsx               wyszukiwanie regex z raportem Excel
    rdr "stary" . -r "nowy"                             pokazuje, co by się zmieniło
    rdr "stary" . -r "nowy" --apply --backup D:\kopie   zamienia, zachowując kopie oryginałów
    rdr --saved "Nazwa" -o raport.csv                   uruchamia wyszukiwanie zapisane w programie

**Bez `--apply` nic nie jest zmieniane.** Zamian z wiersza poleceń nie da się cofnąć w oknie, więc używaj
`--backup`. Kody wyjścia: 0 znaleziono, 1 nic nie znaleziono, 2 błędy.

<a name="s16"></a>

## 16. Skróty klawiszowe

| Klawisz | Działanie |
|---|---|
| Enter (w polach) / Ctrl+Enter | Szukaj |
| Esc | Zatrzymaj |
| F3 / Shift+F3 | Następne dopasowanie / Poprzednie dopasowanie |
| Ctrl+F | Pole Znajdź |
| Ctrl+Shift+F | Filtruj wyniki |
| Ctrl+Shift+R | Zamień wszystko |
| Ctrl+Z | Cofnij ostatnią zamianę |
| Ctrl+Shift+Z | Historia zamian |
| Ctrl+M | Wielokrotna zamiana |
| Ctrl+S / Ctrl+O | Zapisz to wyszukiwanie / Zapisane wyszukiwania |
| Ctrl+E | Eksportuj wyniki |
| Ctrl+H | Historia |
| Ctrl+, | Ustawienia |
| F1 | Samouczek wyrażeń regularnych |
| F2 | Pomoc dla regex |
| F4 | Panel podglądu |
| Enter (Podgląd zamiany) | Zamień w tym pliku |
| Spacja | Zaznacz wybrane / Odznacz wybrane |
| Ctrl+Q | Zakończ |

<a name="s17"></a>

## 17. Pytania i problemy

**Oczekiwanego pliku nie ma w wynikach.** Sprawdź maskę plików, pole *Wyklucz*, opcję *Podfoldery* i
przycisk *Filtry* (wyróżniony, gdy jest aktywny). Sprawdź też, czy pole *Filtruj wyniki* jest puste.

**Pliki Word, Excel lub PDF nie zostały zmienione.** Są tylko przeszukiwane: program nigdy ich nie zmienia.

**Dziwne znaki w podglądzie.** Plik używa nietypowego kodowania: ustaw je w
*Narzędzia → Ustawienia → Kodowanie*.

**„Nieprawidłowe wyrażenie”.** Przy włączonym *Regex* znaki takie jak `( ) [ ] . * + ? \ |` mają specjalne
znaczenie. Aby szukać ich dosłownie, poprzedź je znakiem `\` (`\.` znajduje kropkę) albo wyłącz *Regex*.

**Pierwsze wyszukiwanie jest wolne.** Zwykle program antywirusowy sprawdza każdy plik przy otwarciu. Kolejne
wyszukiwania w tym samym folderze są dużo szybsze dzięki pamięci podręcznej wyszukiwania.

**Przez pomyłkę coś zamieniłem.** Naciśnij **Ctrl+Z** (*Historia zamian*: Ctrl+Shift+Z) albo weź pliki z folderu kopii zapasowych.

**Wyszła nowa wersja, ale program o tym nie mówi.** Sprawdź, czy *Sprawdzaj aktualizacje przy uruchomieniu* jest włączone
(*Narzędzia → Ustawienia → Ogólne → Aktualizacje*), albo użyj *Pomoc → Sprawdź aktualizacje*.
Sprawdzanie wymaga dostępu do internetu i github.com.

**Zgłoszenie problemu lub pomysłu:** otwórz [issue](https://github.com/GualinoStefano/RegexReplacePro/issues) na
GitHubie.

---

RegexReplace Pro to wolne oprogramowanie (GNU GPL 3.0). Jeśli Ci się przydaje, możesz wesprzeć jego rozwój
[darowizną](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
