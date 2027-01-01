# Specificații interne ale probelor

> SPOILERE. Generat de `physical-product/generator/forms.py` din `specs.json`, `missions/*.json` și `puzzles.json`. Duratele și dificultățile sunt estimări de proiectare, nevalidate cu familii.

## M1 · Poarta fără adresă

- **Rol în poveste:** Prima reușită. Arată că lipsește ceva și că apa (reflexia) ține minte mai mult decât zidul.
- **Plic:** Bufnița (418)
- **Componente:** Casa și lacul, Rama ferestrei
- **Condiții:** niciuna
- **Durată estimată:** 5–7 min · **Dificultate:** 1/5
- **Contribuția copilului:** Găsește diferențele dintre casă și reflexie.
- **Contribuția adultului:** Leagă textul gravat pe ramă de cele trei candidate.

**Raționament**

1. Comparați fiecare rând de ferestre cu reflexia lui. Rândurile sunt în ordine inversă în apă.
2. Trei ferestre există numai în apă: Pana (sus), Spirala (mijloc), Coroana (jos). În zid, locurile lor sunt zidite.
3. Rama poartă gravat FĂRĂ PERDELE și ÎNTRE DOUĂ LUMINI. Toate trei sunt fără perdele, dar numai Spirala are ferestre luminate de ambele părți.

**Etapa `fereastra`** — Ce semn purta fereastra care a dispărut?

- Soluție: SPIRALĂ
- Acceptat (fără diferență de diacritice sau majuscule): spirala
- Indiciul 1: Comparați casa cu imaginea ei din lac, fereastră cu fereastră. Apa arată rândurile de la coadă la cap.
- Indiciul 2: Trei ferestre se văd numai în apă. Cuvintele gravate pe ramă spun care dintre ele este cea adevărată: fără perdele, între două lumini.
- Indiciul 3: Ferestrele visate de apă sunt Pana, Spirala și Coroana. Numai Spirala are lumină și în stânga, și în dreapta. Răspuns: SPIRALĂ.

- **Mod de eșec:** Familia ignoră rama. Indiciul 2 o numește.
- **Ambiguitate posibilă:** Cârligul de ferestre stinse/aprinse se vede și alb-negru: geamul stins e mult mai închis.
- **Recuperare dacă se pierde o piesă:** Fără ramă: citiți cele trei gravuri din acest ghid. Rama este necesară din nou la nucleu; se poate retipări.
- **Note fizice:** Deschiderile ramei sunt folosite abia la M9.
- **Diagramă rezolvată:** `solutions/puzzle-verification/m1-solved.svg`

## M2 · Legile materiei

- **Rol în poveste:** Aduce obiecte reale ale familiei în poveste și stabilește că lucrurile au legi.
- **Plic:** Vulpea (275)
- **Componente:** Masa cu praf, Cană goală, Carte, Fruct, Lingură, Cheie, Legile materiei, Sigiliul MATERIE
- **Condiții:** m1
- **Durată estimată:** 6–8 min · **Dificultate:** 2/5
- **Contribuția copilului:** Aduce obiectele, le atinge, spune din ce sunt făcute și le mută.
- **Contribuția adultului:** Combină restricțiile.

**Raționament**

1. Fructul (a crescut) stă la mijloc, pe urma 3.
2. Lingura și cheia (metal) ocupă urmele 4 și 5, în partea lunii.
3. Cana (goală) nu atinge fructul, deci este pe urma 1, iar cartea pe urma 2.
4. Cheia (deschide) e cât mai departe de carte: urma 5. Lingura rămâne pe 4.

**Etapa `ordine`** — Așezați obiectele pe urmele din praf, apoi arătați-mi ordinea, de la soare spre lună.

- Soluție: CANĂ · CARTE · FRUCT · LINGURĂ · CHEIE
- Acceptat (fără diferență de diacritice sau majuscule): ['cana', 'carte', 'fruct', 'lingura', 'cheie']
- Indiciul 1: Luați obiectele în mână. Care e din metal? Care a crescut? Care e gol? Legile vorbesc despre ce sunt, nu despre cum se numesc.
- Indiciul 2: Fructul stă la mijloc. Cele două obiecte de metal stau împreună în partea lunii. Cana nu se atinge de fruct.
- Indiciul 3: De la soare spre lună: CANĂ, CARTE, FRUCT, LINGURĂ, CHEIE.

- **Mod de eșec:** Masa este privită invers. Soarele și luna fixează direcția.
- **Ambiguitate posibilă:** Lingură de lemn: cartonașul precizează metal.
- **Recuperare dacă se pierde o piesă:** Orice cartonaș poate fi înlocuit cu obiectul real sau cu un bilet.
- **Note fizice:** Sigiliul MATERIE se deschide după validare.
- **Diagramă rezolvată:** `solutions/puzzle-verification/m2-solved.svg`

## M3 · Coridorul ecoului

- **Rol în poveste:** Introduce Ecoul ca regulă fizică: repetă ultimul pas.
- **Plic:** Ariciul (639)
- **Componente:** Planul coridorului, Dicționarul rupt, Șirul pașilor, Jetonul călătorului
- **Condiții:** m2
- **Durată estimată:** 8–10 min · **Dificultate:** 3/5
- **Contribuția copilului:** Mută jetonul și observă melcii.
- **Contribuția adultului:** Deduce semnele lipsă și ține șirul.

**Raționament**

1. Dicționarul dă soarele (dreapta) și luna (opusul lui, stânga).
2. Din locul de plecare singura ieșire este în sus, deci steaua = sus. Norul rămâne jos.
3. Pe fiecare dală cu melc se repetă ultimul pas. Literele pe care calcă pașii repetați: P, R, A, G.
4. Ultimul pas ajunge la ușă, ceea ce confirmă traseul.

**Etapa `cuvant`** — Ce cuvânt lasă în urmă pașii repetați?

- Soluție: PRAG
- Acceptat (fără diferență de diacritice sau majuscule): ['prag', 'pragul']
- Indiciul 1: Dicționarul e rupt, dar din locul de plecare un singur drum e deschis. Așa aflați ce înseamnă primul semn.
- Indiciul 2: Steaua urcă, norul coboară, soarele merge la dreapta, luna la stânga. Când ajungeți pe un melc, mai faceți o dată ultimul pas și notați litera pe care ați ajuns.
- Indiciul 3: Sus, sus (melc: încă o dată sus, P), dreapta, sus (melc: sus, R), dreapta, dreapta, dreapta (melc: dreapta, A), jos (melc: jos, G), stânga, la ușă. Cuvântul este PRAG.

- **Mod de eșec:** Se uită repetarea; traseul se lovește de zid, deci greșeala se vede.
- **Ambiguitate posibilă:** Literele de pe traseul obișnuit sunt momeală; biletul spune că s-au pierdut.
- **Recuperare dacă se pierde o piesă:** Jetonul poate fi orice monedă.
- **Note fizice:** Traseul se verifică prin ușa finală.
- **Diagramă rezolvată:** `solutions/puzzle-verification/m3-solved.svg`

## M4 · Amintirea furată

- **Rol în poveste:** Prima dovadă că Ecoul nu fură: lasă frunze.
- **Plic:** Cerbul (152)
- **Componente:** Camera, dimineața, Camera, la prânz, Camera, seara, Ce are voie timpul, Sigiliul MEMORIE
- **Condiții:** m3
- **Durată estimată:** 8–10 min · **Dificultate:** 2/5
- **Contribuția copilului:** Comparație vizuală, punctul forte la 8–10 ani.
- **Contribuția adultului:** Separă schimbările firești de cele străine.

**Raționament**

1. Lumina, ceasul, lumânarea, floarea, pisica și perdelele se schimbă firesc.
2. Dimineața: vela bărcii din tablou este o frunză. La prânz: medalionul covorului. Seara: desenul de pe ceainic.
3. Semnul comun este frunza.

**Etapa `straine`** — Ce lucru a fost schimbat în fiecare imagine, deși timpul nu avea voie să-l atingă?

- Soluție: TABLOUL · COVORUL · CEAINICUL
- Acceptat (fără diferență de diacritice sau majuscule): ['tablou', 'covor', 'ceainic']
- Indiciul 1: Într-o zi, multe se schimbă singure: lumina, ceasul, lumânarea, floarea, pisica. Căutați lucruri pictate sau țesute.
- Indiciul 2: În fiecare imagine e un singur lucru străin. Uitați-vă la tablou, la covor și la ceainic și comparați-le în toate trei.
- Indiciul 3: Dimineața: TABLOUL. La prânz: COVORUL. Seara: CEAINICUL.

**Etapa `urma`** — Mâna care a schimbat cele trei lucruri a lăsat de fiecare dată același semn. Care?

- Soluție: FRUNZĂ
- Acceptat (fără diferență de diacritice sau majuscule): frunza
- Indiciul 1: Priviți de aproape vela bărcii, mijlocul covorului și burta ceainicului, numai în imaginile schimbate.
- Indiciul 2: Semnul are nervuri și cade toamna.
- Indiciul 3: Este o FRUNZĂ. Aceleași frunze care au fost șterse de pe geam.

- **Mod de eșec:** Se aleg ceasul sau lumânarea. Biletul explică ce are voie timpul.
- **Ambiguitate posibilă:** Perna cu patru luni este identică în toate imaginile, intenționat; va fi folosită la M6.
- **Recuperare dacă se pierde o piesă:** Orice două imagini plus acest ghid sunt suficiente.
- **Note fizice:** Imaginile se păstrează pentru M6.
- **Diagramă rezolvată:** `solutions/puzzle-verification/m4-solved.svg`

## M5 · Podul dintre lumi

- **Rol în poveste:** Podul spune ce își dorește Ecoul: acasă.
- **Plic:** Pisica (864)
- **Componente:** Podul rupt (12 bucăți), Podul dintre lumi
- **Condiții:** m3
- **Durată estimată:** 8–12 min · **Dificultate:** 2/5
- **Contribuția copilului:** Asamblează și vede literele de la distanță.
- **Contribuția adultului:** Organizează marginile și verifică rosturile.

**Raționament**

1. Marginile drepte și cerul/apa dau rândurile de sus și de jos.
2. Cele 12 bucăți formează un dreptunghi de 200 × 130 mm.
3. Pietrele închise la culoare scriu ACASĂ.

**Etapa `pod`** — Unde duce podul?

- Soluție: ACASĂ
- Acceptat (fără diferență de diacritice sau majuscule): ['acasă', 'acasa']
- Indiciul 1: Începeți cu marginile drepte. Cerul și stelele sunt sus, apa e jos.
- Indiciul 2: După ce podul e întreg, uitați-vă numai la pietrele închise din zid. De aproape sunt pete, de departe sunt litere.
- Indiciul 3: Pietrele închise scriu ACASĂ.

- **Mod de eșec:** Literele nu se văd de aproape. Biletul sugerează distanța.
- **Ambiguitate posibilă:** Pietrele închise au și o dungă diagonală, deci nu depind de culoare.
- **Recuperare dacă se pierde o piesă:** Dacă se pierde o bucată din mijloc, cuvântul rămâne lizibil.
- **Note fizice:** Se poate rezolva în paralel cu M4.
- **Diagramă rezolvată:** `solutions/puzzle-verification/m5-solved.svg`

## M6 · Camera obiectelor mute

- **Rol în poveste:** Obiectele din casa reală spun cum își vede Nera ferestrele: ochi.
- **Plic:** Broasca (397)
- **Componente:** Trei obiecte fără nume, Ce țin minte obiectele, Fâșia orelor 1–4, Fâșia orelor 5–8, Fâșia orelor 9–12, Sigiliul REFLEXIE
- **Condiții:** m4, m5
- **Durată estimată:** 9–12 min · **Dificultate:** 3/5
- **Contribuția copilului:** Rezolvă ghicitori, aduce oglinda, vede cuvintele apărând.
- **Contribuția adultului:** Leagă perna de imagini și ora de cele două brațe.

**Raționament**

1. Ghicitorile: OGLINDĂ, PERNĂ, CEAS.
2. Perna din camera pierdută (imaginile de la M4) are patru luni brodate: ora 4. Înregistrarea cu ploaie are patru bătăi de ceas, aceeași informație.
3. La ora 4 fix, brațul lung arată 12, cel scurt arată 4. Brațul lung vorbește primul.
4. O oglindă lipită de marginea de jos a fâșiilor întregește cuvintele. La 12: DOI. La 4: OCHI.

**Etapa `nume`** — Redați celor trei obiecte numele.

- Soluție: OGLINDĂ · PERNĂ · CEAS
- Acceptat (fără diferență de diacritice sau majuscule): [['oglindă', 'oglinda', 'o oglindă'], ['pernă', 'perna', 'o pernă'], ['ceas', 'ceasul', 'un ceas']]
- Indiciul 1: Primul vă arată mereu pe voi. Al doilea vă așteaptă seara. Al treilea aleargă în cerc.
- Indiciul 2: Primul e din sticlă, al doilea e moale, al treilea are limbi, dar nu vorbește.
- Indiciul 3: OGLINDĂ, PERNĂ, CEAS.

**Etapa `privire`** — Ce două cuvinte vă arată obiectele, împreună?

- Soluție: DOI OCHI
- Acceptat (fără diferență de diacritice sau majuscule): ['doi ochi']
- Indiciul 1: Ce poate completa o jumătate de cuvânt? Aduceți o oglindă adevărată sau folosiți un telefon cu ecranul stins. Iar perna despre care e vorba e în camera pierdută.
- Indiciul 2: Lipiți oglinda de marginea de jos a fâșiei, ca literele să se întregească. Pe perna din cele trei imagini sunt patru luni: e ora patru fix. Brațul lung arată 12, cel scurt arată 4.
- Indiciul 3: La 12 scrie DOI, la 4 scrie OCHI. Răspuns: DOI OCHI.

- **Mod de eșec:** Se citesc toate cuvintele fără să se știe care contează. Biletul «Ce țin minte obiectele» dă regula.
- **Ambiguitate posibilă:** DOI OCHI se acceptă numai în această ordine; pentru ordinea inversă aplicația dă un răspuns dedicat.
- **Recuperare dacă se pierde o piesă:** Fără oglindă: telefon cu ecranul stins sau completare cu creionul.
- **Note fizice:** Fâșiile trebuie tăiate exact pe linia de jos.
- **Diagramă rezolvată:** `solutions/puzzle-verification/m6-solved.svg`

## M7 · Scara care se strânge

- **Rol în poveste:** Numele copacului; casa începe să vorbească prin corpul ei (scara bate).
- **Plic:** Liliacul (723)
- **Componente:** Scara, Când bate vântul
- **Condiții:** m4, m5
- **Durată estimată:** 7–9 min · **Dificultate:** 3/5
- **Contribuția copilului:** Numără bătăile și pliază.
- **Contribuția adultului:** Interpretează biletul și verifică alinierea.

**Raționament**

1. Trei grupuri de bătăi: 2, 5, 9.
2. Treapta 2 se pliază în spatele treptei 1 și o trage pe 3. La fel 5 cu 6 și 9 cu 10.
3. Rămân 1, 4, 7, 8, 11 și literele se întregesc: TEI.

**Etapa `scara`** — Ce ascundea scara între trepte?

- Soluție: TEI
- Acceptat (fără diferență de diacritice sau majuscule): ['tei', 'un tei', 'teiul']
- Indiciul 1: Bătăile vin în trei grupuri. Numărați-le separat și uitați-vă la numerele de pe marginea scării.
- Indiciul 2: Grupurile sunt 2, 5 și 9. Treapta cu acel număr se pliază în spatele celei de deasupra, iar vecina de dedesubt se pliază odată cu ea. Pe rând dispar 2 cu 3, 5 cu 6 și 9 cu 10.
- Indiciul 3: Rămân la vedere treptele 1, 4, 7, 8 și 11. Împreună scriu TEI.

- **Mod de eșec:** Se pliază treapta greșită; literele rămân rupte, greșeala se vede imediat.
- **Ambiguitate posibilă:** Toate liniile de pliere sunt identice.
- **Recuperare dacă se pierde o piesă:** Treptele se pot acoperi cu fâșii de hârtie.
- **Note fizice:** Hârtie de cel mult 120 g/m².
- **Diagramă rezolvată:** `solutions/puzzle-verification/m7-solved.svg`

## M8 · Vizitatorul fals

- **Rol în poveste:** Falsul și adevărul: Ecoul este chiar camera dispărută.
- **Plic:** Ursul (581)
- **Componente:** Scrisoarea cu pană, Scrisoarea cu felinar, Scrisoarea cu ancoră, Scrisoarea cu clopot
- **Condiții:** m6, m7
- **Durată estimată:** 10–13 min · **Dificultate:** 4/5
- **Contribuția copilului:** Compară urmele de degete și ține una dintre foi.
- **Contribuția adultului:** Verifică regulile din prima scrisoare și aliniază foile.

**Raționament**

1. Clopotul: trei urme egale în semnătură. Pana: castan în loc de tei. Ancora: o singură persoană hotărăște. Felinarul respectă toate regulile.
2. Detaliu suplimentar: scrisorile false își repetă ultimul cuvânt, ca un ecou.
3. Cele trei scrisori false, suprapuse și ridicate la lumină, scriu SUNT CAMERA.

**Etapa `adevarata`** — Ce sigiliu poartă scrisoarea scrisă cu adevărat de Nera?

- Soluție: FELINARUL
- Acceptat (fără diferență de diacritice sau majuscule): felinar
- Indiciul 1: Aveți nevoie de prima scrisoare a Nerei și de numele copacului. Verificați pe rând semnătura, copacul și promisiunea.
- Indiciul 2: Semnătura adevărată are două urme mari și una mică. Copacul e un tei. Nera cere acordul tuturor celor trei.
- Indiciul 3: Clopotul are trei urme egale, pana vorbește despre castan, ancora lasă o singură persoană să aleagă. Scrisoarea adevărată poartă FELINARUL.

**Etapa `marturisire`** — Ce mărturisesc împreună cele trei scrisori false?

- Soluție: SUNT CAMERA
- Acceptat (fără diferență de diacritice sau majuscule): ['sunt camera', 'eu sunt camera', 'camera', 'sunt o cameră']
- Indiciul 1: Toate scrisorile au jos un oblon cu pătrățele închise. Niciunul nu spune nimic singur. Ce s-ar vedea dacă lumina ar trece prin trei obloane deodată?
- Indiciul 2: Puneți ancora, clopotul și pana una peste alta, cu scrisul spre voi, până când cerculețele din colțuri se potrivesc. Fiecare ține câte o margine. Ridicați-le în fața unei lămpi sau a unei ferestre și priviți literele închise la culoare.
- Indiciul 3: Obloanele suprapuse scriu SUNT CAMERA.

- **Mod de eșec:** Se include și scrisoarea adevărată: mesajul se pierde. Indiciile spun numai cele false.
- **Ambiguitate posibilă:** Fiecare scrisoare falsă greșește exact un criteriu.
- **Recuperare dacă se pierde o piesă:** Dacă lumina e slabă, folosiți lanterna telefonului în spatele foilor sau geamul ziua.
- **Note fizice:** Obligatoriu hârtie de 80 g/m². De verificat la primul tiraj.
- **Diagramă rezolvată:** `solutions/puzzle-verification/m8-solved.svg`

## M9 · Nucleul de hârtie

- **Rol în poveste:** Reface fereastra și dezvăluie că Nera este casa.
- **Plic:** Iepurele (946)
- **Componente:** Nucleul (9 bucăți), Ce a fost de la început, Sămânța de hârtie, Certificatul Gardienilor
- **Condiții:** m8
- **Durată estimată:** 14–18 min · **Dificultate:** 4/5
- **Contribuția copilului:** Asamblează, rotește rama, citește cuvintele, dă nume Ecoului.
- **Contribuția adultului:** Leagă sigiliile, capacul și prima scrisoare.

**Raționament**

1. Panoul din capac este locul celor nouă bucăți. Rama de lemn, trunchiul și pervazul dau pozițiile.
2. Cheia de pe pervaz confirmă asamblarea.
3. Rama din primul plic se așază peste fereastră. MEMORIE (1): ochiul ramei spre clepsidră: CITIȚI LITERELE MARI. REFLEXIE (2): spre picătură: CARE ÎNCEP RÂNDURILE. MATERIE (3): spre munte: PRIMEI MELE SCRISORI.
4. Inițialele împodobite ale primei scrisori: S-U-N-T C-A-S-A.
5. Opțional, ochiul ramei spre cercul gol: DAȚI-MI UN NUME. Familia botează Ecoul.

**Etapa `asamblare`** — Refaceți fereastra. Ce a lăsat cineva pe pervaz?

- Soluție: O CHEIE
- Acceptat (fără diferență de diacritice sau majuscule): cheie
- Indiciul 1: Cele nouă bucăți au nevoie de un loc în care să stea. Ați ridicat acel loc când ați deschis cutia.
- Indiciul 2: Locul este pătratul gol din capacul cutiei. Cuvintele stau în toate direcțiile și nu ajută la așezare: urmați rama de lemn, tulpina și ramurile.
- Indiciul 3: Rândul de sus are arcada, rândul de jos are pervazul, iar trunchiul trece prin mijloc. Pe pervaz este o CHEIE.

**Etapa `nera`** — Cine este Nera?

- Soluție: CASA
- Acceptat (fără diferență de diacritice sau majuscule): ['casa', 'sunt casa', 'este casa', 'e casa', 'nera este casa', 'nera e casa', 'o casă', 'casa însăși']
- Indiciul 1: Puneți peste fereastra refăcută rama pe care o aveți din primul plic. Fiecare sigiliu arată spre ce semn din capac trebuie îndreptat ochiul ramei și al câtelea este la rând.
- Indiciul 2: Citiți câte trei cuvinte, de sus în jos, cu ochiul ramei în sus: întâi clepsidra, apoi picătura, apoi muntele. Mesajul vă trimite la prima scrisoare.
- Indiciul 3: Mesajul este: CITIȚI LITERELE MARI CARE ÎNCEP RÂNDURILE PRIMEI MELE SCRISORI. Literele mari împodobite din prima scrisoare, de sus în jos, scriu SUNT CASA. Nera este CASA.

- **Mod de eșec:** Cuvintele sunt citite în altă ordine: fraza sună greșit și se corectează singură.
- **Ambiguitate posibilă:** Cuvintele momeală nu formează propoziții în nicio poziție a ramei.
- **Recuperare dacă se pierde o piesă:** Fără un sigiliu: încercați cele patru poziții ale ramei.
- **Note fizice:** Rama și nucleul trebuie imprimate la aceeași scară (100%).
- **Diagramă rezolvată:** `solutions/puzzle-verification/m9-solved.svg`
