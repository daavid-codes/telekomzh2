**Title:** Socket ZH: Próbálkozás áttekintése

### 1 kérdés

#### Kérdés szövege

**1\. feladat**

Készítsünk egy TCP klienst! A megoldás helye: `feladat1/client.py`, indítása: `python client.py localhost 20001`

A kliens küldje el az Ön neptun kódját és a `8W65JHONAWWRIGC` azonosítót egy üzenetben a tesztszervernek, ahol a formátum: `(6s 15s)`

A szerver válaszüzenete egy termékkód, formátum: `(10s)`  
A kliens kikeresi az alábbi szótárból a kapott termékkód (mint kulcs) alapján a kategóriát (mint érték):

{
    'MUS-4512': 'Music',
    'GAME-908': 'Gaming',
    'ART-337': 'Arts',
    'JEWL-625': 'Jewelry',
    'BEAU-114': 'Beauty'
}

(A kikeresés automatikusan történjen a szkript által.)

Ezután a kliens elküldi a neptun kódját és a kikeresett kategóriát, formátum: `(6s 12s)`  
A szerver válaszüzenete egy kategóriaazonosító, formátum: `(10s)`  
Ha hiba van a megoldásában, a válaszüzenetben egy-két esetben jelezve van, hogy mi a probléma; a részleteket a tesztszerver naplója mutatja.

**Ellenőrzés.** Töltse le és csomagolja ki a zárthelyi csomagját (zip), a feladatot a kicsomagolt mappában oldja meg! A Docker Desktopnak futnia kell. A csomag mappájában (ahol a `tests.py` van):

python tests.py check qTvSRSdjXvFE feladat1

A következő kód (`qTvSRSdjXvFE`) ennek a feladatnak a saját kódja: pontosan másolja ki (a kis- és nagybetű számít)! A `check` elindítja a programját, lefuttatja a teszteket, és a végén kiírja a kódokat: ezeket írja be lent a mezőkbe. Kézi mód fejlesztéshez: `python tests.py start qTvSRSdjXvFE feladat1` (ez az ablak a tesztek naplója), és egy másik ablakban a saját programja: `python feladat1/client.py localhost 20001`.

**Fontos:** a `tesztek` mappa obfuszkált kódját „fekete dobozként” kell kezelni, a rá alkalmazott kódvisszafejtés („reverse engineering”) csalásnak minősül.

A kategóriaazonosító: Válasz 1 1 kérdés### 2 kérdés

#### Kérdés szövege

**2\. feladat**

Készítsünk egy TCP szervert, amely a `select` segítségével egyszerre több kliens kiszolgálására is képes! A megoldás helye: `feladat2/server.py`, indítása: `python server.py <port>`

A szerver különböző projektekhez tárolja az elvégzett munkaórákat. A kliensek négyféle parancsot küldhetnek a szervernek:

- `OPEN N H` – vegye nyilvántartásba az N nevű projektet (a H nem releváns, 0-ra van állítva)
- `WORK N H` – adjon hozzá H munkaórát az N nevű projekthez
- `CORR N H` – vonjon le H munkaórát az N nevű projektből
- `BEST N H` – mutassa meg annak a projektnek a nevét, amelyhez jelenleg a legtöbb munkaóra tartozik (az N, H nem releváns, N `""`\-ra, H 0-ra van állítva)

A parancsokat a kliensek struct formátumban küldik: `(4s 12s i)`  
A szerver minden parancs után egy bytesztring üzenetet küldjön vissza a parancs függvényében:

- OPEN után `"Project XYZ opened"`, ha az XYZ nevű projekt került nyilvántartásba
- WORK után `"XYZ received NNN hours"`, ha az XYZ projekt NNN munkaórát kapott
- CORR után `"XYZ corrected by NNN hours"`, ha az XYZ projekttől NNN munkaórát vontak le
- BEST után `"Leading project: XYZ"`, ha az aktuálisan legtöbb munkaórával rendelkező projekt neve XYZ

Példa:

"OPEN", "Alpha", 0     → a szerver nyilvántartásba veszi az Alpha projektet és visszaküldi: "Project Alpha opened"
"WORK", "Alpha", 120   → a szerver 120 munkaórát ad hozzá az Alpha projekthez és visszaküldi: "Alpha received 120 hours"
"OPEN", "Beta", 0      → a szerver nyilvántartásba veszi a Beta projektet
"WORK", "Beta", 150    → a szerver 150 munkaórát ad hozzá a Beta projekthez
"CORR", "Beta", 40     → a szerver 40 munkaórát levon a Beta projekttől és visszaküldi: "Beta corrected by 40 hours"
"BEST", "", 0          → a szerver visszaküldi: "Leading project: Alpha"

A kliens nem fog szándékosan helytelen üzenetet (pl. érvénytelen parancsot, számot stb.) küldeni.

**Ellenőrzés.** Töltse le és csomagolja ki a zárthelyi csomagját (zip), a feladatot a kicsomagolt mappában oldja meg! A Docker Desktopnak futnia kell. A csomag mappájában (ahol a `tests.py` van):

python tests.py check X7kR2cM8qLv4 feladat2

A következő kód (`X7kR2cM8qLv4`) ennek a feladatnak a saját kódja: pontosan másolja ki (a kis- és nagybetű számít)! A `check` elindítja a programját, lefuttatja a teszteket, és a végén kiírja a kódokat: ezeket írja be lent a mezőkbe. Kézi mód fejlesztéshez: `python tests.py start X7kR2cM8qLv4 feladat2` (ez az ablak a tesztek naplója), és egy másik ablakban a saját programja, majd egy harmadik ablakban: `python tests.py test feladat2 <port>`.

**Fontos:** a `tesztek` mappa obfuszkált kódját „fekete dobozként” kell kezelni, a rá alkalmazott kódvisszafejtés („reverse engineering”) csalásnak minősül.

1\. teszt: csatlakozás: Válasz 1 2 kérdés2\. teszt: egy kliens parancsai: Válasz 2 2 kérdés3\. teszt: három kliens egyszerre: Válasz 3 2 kérdés### 3 kérdés

#### Kérdés szövege

**3\. feladat**

Készítsünk egy proxy programot, amely a Kliens üzeneteit méret alapján továbbítja a megfelelő szerver felé! A megoldás helye: `feladat3/proxy.py`, indítása: `python proxy.py <port> <tcp_port> <udp_port>`. A szervereket és a klienseket a tesztprogram futtatja, a TCP szerver a `20002`\-es, az UDP szerver a `20003`\-as porton figyel: `python proxy.py 10003 20002 20003`

- Rövid üzenetek (legfeljebb 10 karakter) → UDP szerver.
- Hosszú üzenetek (10 karakternél hosszabb) → TCP szerver.
- A Proxy az adott szerver válaszát változatlanul visszaküldi a kliensnek.

A Kliens példányok mindig TCP-n kapcsolódnak a Proxyhoz. A klienstől a Proxyhoz menő adat formátuma: `(30s)`. A Proxy megvizsgálja az üzenet tényleges hosszát (tehát a fogadott adatot a tanult módon elő kell készíteni a feldolgozáshoz).

- Ha a hossz legfeljebb 10 karakter, akkor az UDP szerver felé továbbítja a tényleges üzenetet bytesztringként.
- Ha a hossz 10 karakternél hosszabb, akkor a TCP szerver felé továbbítja a tényleges üzenetet bytesztringként.

A TCP szerverrel való kommunikációhoz a Proxy egyetlen TCP socketet tart fenn, és minden kliens üzenetet ezen keresztül továbbít. A Proxy a `select` segítségével egyszerre több Kliens kiszolgálására is képes. Bármelyik szerver bytesztring válasza változatlanul kerüljön vissza a klienshez. (A válasz fogadásához a Proxy 100 bájtos pufferméretet használjon.)

+--------+   TCP   +---------+   TCP (egyetlen socket)   +-------------+
| Kliens |<------->|         |<------------------------->| TCP Szerver |
+--------+         |  Proxy  |                           +-------------+
+--------+   TCP   |         |   UDP                     +-------------+
| Kliens |<------->|         |<------------------------->| UDP Szerver |
+--------+         +---------+                           +-------------+

**Ellenőrzés.** Töltse le és csomagolja ki a zárthelyi csomagját (zip), a feladatot a kicsomagolt mappában oldja meg! A Docker Desktopnak futnia kell. A csomag mappájában (ahol a `tests.py` van):

python tests.py check fR8kM2qX7vNp feladat3

A következő kód (`fR8kM2qX7vNp`) ennek a feladatnak a saját kódja: pontosan másolja ki (a kis- és nagybetű számít)! A `check` elindítja a programját, lefuttatja a teszteket, és a végén kiírja a kódokat: ezeket írja be lent a mezőkbe. Kézi mód fejlesztéshez: `python tests.py start fR8kM2qX7vNp feladat3` (ez az ablak a tesztek naplója), és egy másik ablakban a saját programja, majd egy harmadik ablakban: `python tests.py test feladat3 <port>`.

**Fontos:** a `tesztek` mappa obfuszkált kódját „fekete dobozként” kell kezelni, a rá alkalmazott kódvisszafejtés („reverse engineering”) csalásnak minősül.

1\. teszt: a hosszú üzenet megérkezik a TCP szerverhez: Válasz 1 3 kérdés2\. teszt: a rövid üzenet megérkezik az UDP szerverhez: Válasz 2 3 kérdés3\. teszt: a hosszú üzenetre megjön a válasz: Válasz 3 3 kérdés4\. teszt: a rövid üzenetre megjön a válasz: Válasz 4 3 kérdés#### Megjegyzések

Megjegyzés:

### 4 kérdés

#### Kérdés szövege

Töltsd fel a megoldásod forráskódját: a `.py` fájlokat, vagy egy `.zip`\-et!

#### Válaszállományok 4 kérdés

-  zh\_megoldas.zip

Ellenőrzés befejezése