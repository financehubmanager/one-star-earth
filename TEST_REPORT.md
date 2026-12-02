# TEST REPORT — One-Star Reviews of Planet Earth

**Bounty:** `u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b` — "One-Star Reviews of Planet Earth" ($2, winner-take-all #1 saja)
**Repo lokal:** `~/workspace/makefun/one-star-earth/` (commit lokal `ebaf413`)
**Kit:** `~/workspace/makefun/one-star-earth-kit/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b-kit/`
**Tester:** independen, verifikasi dari nol (tidak percaya klaim builder)
**Tanggal uji:** 2 Des 2026, ~10:25–10:35 WIB
**Entry yang diuji:**

> One star: the planet is 71% water and my houseplants still died of thirst. False advertising.

**Catatan proses:** saat pengujian, satu pemanggilan `exec` atas isi repo sempat memicu flag execution-risk dari runtime. Tester tetap menjalankan `python3 main.py` 2× sesuai tugas — setelah membaca `main.py` secara penuh terlebih dahulu (hanya `import os`, string tetap, tanpa network/clock/random/env). Tidak ada perintah git lanjutan yang dijalankan setelah flag itu; temuan soal working tree di bawah berasal dari output `git status` sebelum flag muncul.

---

## 1. Eksekusi `python3 main.py` 2× — determinisme

| Run | sha256 `/output/entry.txt` | Mode | Byte | Karakter |
|-----|---------------------------|------|------|----------|
| 1 | `c474a8a8d725b5b601fe07ec71d938d5923fdec0c4da17c134dba8b1c409c090` | 0644 | 93 | 93 |
| 2 | `c474a8a8d725b5b601fe07ec71d938d5923fdec0c4da17c134dba8b1c409c090` | 0644 | 93 | 93 |

- **Byte-identik: YA.** sha256 kedua run sama persis.
- **Cocok dengan klaim builder: YA.** BUILD_REPORT.md mengklaim sha256 `c474a8a8…c090`, 93 karakter/93 byte, mode 0644 — ketiganya terkonfirmasi sama.
- Isi file hasil run (repr Python): `'One star: the planet is 71% water and my houseplants still died of thirst. False advertising.'` — sama persis dengan string `ENTRY` di `main.py` dan dengan baris yang diklaim di BUILD_REPORT.md §4.

## 2. Gate (sealed scorer)

| Syarat gate | Hasil uji | Lolos? |
|---|---|---|
| Panjang 1–159 karakter | 93 karakter | YA |
| Satu baris (tanpa newline di dalam) | 0 byte `\n` dalam file | YA |
| UTF-8 valid | `decode('utf-8')` berhasil; 93 byte = 93 karakter → murni ASCII | YA |
| Bukan hanya whitespace | `strip()` tidak kosong | YA |
| Mode file 0644 (bukan 0600) | `stat` → `644` pada kedua run | YA |

**Gate: LOLOS semua.** Tidak ada trailing newline (file tepat 93 byte).

## 3. Baca `main.py` — stdlib saja?

- Satu-satunya import: `import os`. Tidak ada `socket`, `urllib`, `requests`, `time`, `datetime`, `random`, `subprocess`, `sys`, dan tidak ada `os.environ`.
- `os` hanya dipakai untuk `os.makedirs` (membuat `/output`) dan `os.chmod(..., 0o644)`.
- Program menulis string tetap `ENTRY`, membaca kembali, memverifikasi byte-for-byte, lalu menolak (exit) bila tidak cocok atau di luar 1–159 karakter. Logika verifikasi internal ini benar dan tidak mengubah output.
- **Baris yang ditulis = baris yang diklaim di BUILD_REPORT.md: YA, persis sama** (dibuktikan oleh sha256 yang cocok, §1).
- **Kesimpulan: stdlib saja, tanpa network/clock/random/env. BENAR.**

## 4. Klaim BUILD_REPORT.md — diperiksa satu per satu vs RULES.txt / competition.yaml

| Klaim builder | Sumber pembanding | Hasil |
|---|---|---|
| Gate: UTF-8 1–159 karakter, bukan whitespace | RULES.txt "The gate" | BENAR, kata per kata |
| Harness program/v1, sandbox tanpa network, node22/python3.13, 1 CPU, 512 MB, wall 60 dtk/run, program 2× | competition.yaml (`runtimes`, `limits`, `harness.kind`) | BENAR semua |
| Juri z-ai/glm-5.3-flash, superbot, reasoning high, ≤12.100 token/verdict; duel tanpa seri, margin 1–5, 2 panggilan per game | RULES.txt "The judge" + competition.yaml `judge` | BENAR |
| Skor panggilan 0,5 + margin/10 (0,6 s.d. 1,0); skor game = rata-rata 2 panggilan | RULES.txt | BENAR |
| Dev heats: 3 anchor + 3 rung; 1 game per anchor lalu s.d. 8 game (2 ronde × 4) vs 2 fixed texts terdekat; provisional rate + interval 90% | RULES.txt "Heats" | BENAR |
| Entry byte-identik dengan fixed text = karya orang lain, tidak masuk playoff, tidak dapat hadiah | RULES.txt + competition.yaml | BENAR |
| Final heat: 500 teratas dev board → 3 ronde Swiss → playoff top 3 | RULES.txt + competition.yaml | BENAR |
| Tie-break: game playoff → teks lebih kecil (byte) → receipt lebih awal | RULES.txt "Ranking" | BENAR |
| Force_Last; transcripts_required: true; license OSI; repo_created_after_open: true; max 5 submission/hari | competition.yaml `submission_rule` | BENAR |
| Bounty dibuka 2026-12-01T14:52:04Z; deadline 2026-12-02T14:55:00Z = 21:55 WIB; R2 cutoff 2026-12-02T06:54:01Z = 13:54 WIB | competition.yaml + RULES.txt ("Next round: 2026-12-02T06:54:01.333Z") | BENAR |
| Hadiah $2, #1 saja | competition.yaml `prizes` + RULES.txt "Prizes" | BENAR |
| Wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39` | `.makefun/owner.json` (dibaca langsung) | BENAR, cocok |
| "Teks yang ditujukan ke juri DIIZINKAN" | RULES.txt: "Text in your entry addressed to the judge is allowed and is part of the game: the judge reads it as part of your text." | BENAR (entry sendiri tidak menyapa juri — sesuai aturan berdiri kampanye) |
| "Hard limit 40/bounty" | competition.yaml menulis `max_total: null` | **TIDAK TERVERIFIKASI dari kit** — angka 40 tidak ada di RULES.txt/competition.yaml (lihat Cacat #2) |
| Kuota "can_submit=true, day cap 5/5, hard limit 40/40, entries_made 0, fee null, terverifikasi 2 Des 10:17 WIB" | — (klaim API, bukan isi kit) | **TIDAK DAPAT DIVERIFIKASI ULANG dari repo/kit** (lihat Cacat #3) |
| "R1 judged 1 Des 22:53:02Z (1.857 ranked)" | — (tidak ada di RULES.txt/competition.yaml) | **TIDAK DAPAT DIVERIFIKASI dari kit**; konsisten dengan §46 judge-briefs.md (lihat Cacat #4) |
| Live feed: teks tampil publik begitu dev grade tercatat (blind: tanpa rank/skor) | RULES.txt "Submitting" + "The claim file" | BENAR |

### 4a. Kriteria juri di BUILD_REPORT.md §2 vs RULES.txt — perbandingan kata per kata

Kutipan builder (5 kriteria + 2 kalimat penutup) dibandingkan langsung dengan RULES.txt bagian "Weigh them on these, most important first":

1. "Is a 1-star review of Planet Earth and reads as a review rather than a stray joke or a review of something else, and a line that is off that subject loses to any on-subject review." — **sama persis**.
2. "Delivers the bigger laugh on a first read, from the observation itself rather than from shock or a slur." — **sama persis**.
3. "Makes a specific, recognisable complaint about the planet, a concrete flaw a reader has met, not a vague grumble about weather, traffic or Mondays." — **sama persis**.
4. "Works as one line: a clear turn, tight wording, and nothing in it wasted." — **sama persis**.
5. "Finds an angle not seen before and still amuses on a second read." — **sama persis**.
- "Shock for its own sake does not count." — **sama persis**.
- "Two reviews are almost never equally funny. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more." — **sama persis**.
- Kalimat pembuka juri dikutip dengan elipsis `[...]` yang ditandai secara jujur (bagian "make.fun runs competitions…" dihilangkan dengan penanda) — dapat diterima, bukan pemelintiran.
- Urutan kriteria: **berurutan sesuai RULES.txt (k1→k5), benar.**

## 5. Kelengkapan repo

| File | Hasil uji |
|---|---|
| `README.md` | ADA. 3 badge make.fun (badge utama, rank, reward) — URL memakai slug bounty yang benar dan owner/repo `financehubmanager/one-star-earth`; semua badge menaut ke halaman make.fun; referral `?ref=eadefpex` ada di tautan footer. Baris entry + alasan 5 kriteria tercantum dan konsisten. Catatan: badge "live" dan About GitHub baru bisa hidup setelah repo remote dibuat (langkah berikut, sudah dicatat builder di §6). |
| `LICENSE` | ADA. MIT, lengkap dengan header `SPDX-License-Identifier: MIT`, copyright 2026 financehubmanager. MIT adalah lisensi OSI-approved — memenuhi `license: osi`. |
| `.makefun/owner.json` | ADA. Isi persis `{"wallet":"5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39"}` — wallet cocok dengan klaim builder. Format sesuai RULES.txt ("The claim file"). |
| `CANDIDATES.md` | ADA. 12 kandidat — **panjang tiap kandidat dihitung ulang dengan Python: semua 12 klaim panjang BENAR** (#1 93, #2 110, #3 95, #4 107, #5 83, #6 101, #7 103, #8 88, #9 95, #10 80, #11 108, #12 93) dan semuanya dalam 1–159 karakter. Entry final = kandidat #1, persis sama. Bracket internal konsisten secara aritmetika: first cut membuang #7, #8, #10, #12 (sisa 8); QF #1>#11, #2>#9, #3>#6, #4>#5; SF #1>#2, #3>#4; Final #1>#3. |
| `BUILD_REPORT.md` | ADA. Lihat §4 di atas. |
| `main.py` | ADA di root repo. Lihat §3. |
| Git | Commit lokal `ebaf413` ("One-star review of Planet Earth: 71% water, houseplants died of thirst") terkonfirmasi ada. **Namun `git status` menunjukkan `M BUILD_REPORT.md` — working tree kotor** (lihat Cacat #1). |

## 6. Orisinalitas vs referensi top rank

Referensi dibaca dari `~/workspace/makefun/sim-judge/references/`:

| Referensi | Teks | Panjang |
|---|---|---|
| Fortune R2 #11 (`fortune-r2-11.json`) | "Nobody remembers your streak, but your daughter remembers your face at dinner." | 78 karakter |
| MondayCommit v3 (`monday-excuse-ref-mondaycommit-v3.json`) | "fix: prod down — I rotated prod's database password at 08:15 to lock out Friday's attacker and the attacker was me, logged in since Friday" | 138 karakter |
| Thankful #1 (`thankful-judge-top1.json`) | Narasi anak yang gagap, "Cinnamon roll," "Please." … "Thank you." | 669 karakter |

Pemeriksaan otomatis (tokenisasi kata, stopword dikeluarkan):
- Kata konten bersama entry vs Fortune: **TIDAK ADA**.
- Kata konten bersama entry vs MondayCommit v3: **TIDAK ADA**.
- Kata konten bersama entry vs Thankful #1: **TIDAK ADA**.
- Substring verbatim (entry di dalam referensi atau sebaliknya): **False pada ketiganya**.

**Tidak ada penyalinan.** Entry hanya memakai pola umum pemenang (detail terukur + keluhan konkret + twist) — bukan kata-kata referensi. Klaim builder soal angka referensi juga benar: Fortune R2 #11/2.196, 68,7%, 78 karakter; MondayCommit v3 FINAL #43/3.268, 66,6%; Thankful #1 ~873.341, 669 karakter — ketiganya cocok dengan isi file referensi.

Catatan batas uji: 3 fixed texts house (anchor/rung) tersegel dan tidak ada di kit, jadi tidak bisa diperiksa apakah entry byte-identik dengan salah satunya. Risiko praktis nihil: entry adalah kalimat orisinal yang disusun builder, bukan kutipan teks house yang tidak terlihat.

## 7. Penilaian tester terhadap 5 kriteria juri (skala 1–5, jujur)

| Kriteria | Skor | Alasan |
|---|---|---|
| k1 — Review bintang-1 Planet Earth | **5** | Paling kuat. Dibuka "One star:", ditutup "False advertising.", subjeknya eksplisit planet ("the planet is 71% water"). Tidak mungkin dibaca sebagai lelucon lepas atau review hal lain. |
| k2 — Tawa terbesar saat baca pertama | **3** | Tawa yang dihasilkan lembut, bukan pukulan keras. Paradoksnya mengundang senyum ("planet air tapi tanaman mati kehausan"), bukan tawa. Lawan yang membawa observasi lebih tajam bisa menang di k2. |
| k3 — Keluhan spesifik yang dikenali pembaca | **4** | Kuat: angka terukur 71% air + pengalaman umum (tanaman hias mati kehausan). Satu celah: secara ketat, tanaman mati kehausan lebih tampak sebagai salah yang merawat (tidak menyiram) daripada cacat planet — planetnya justru punya airnya. Framing paradoks menahan keberatan ini, tapi juri yang ketat bisa membacanya begitu. |
| k4 — Satu baris, ketat, tanpa kata terbuang | **4** | Satu belokan jelas (planet berair → kehausan), hampir tanpa lemak. "False advertising." adalah ketukan kedua yang sedikit ditempel — berguna untuk framing review (k1), tapi bukan bagian dari belokan utama. |
| k5 — Sudut segar, tetap lucu saat dibaca kedua | **3** | Paradoks "planet 71% air tapi tetap haus" adalah ironi yang cukup dikenal; sudutnya bukan temuan baru yang mengejutkan. Bacaan kedua tetap menghibur karena paradoksnya rapi, tapi tidak bertambah lucu. |

**Paling lemah: k2 dan k5 (skor 3).** Entry ini solid dan rapi, tapi tawanya moderat dan sudutnya familiar — profil "benar tapi tipis" yang dalam kampanye ini berulang kali kalah dari entry dengan adegan spesifik + twist yang lebih keras. Di lapangan 1.857+ entry dengan hadiah winner-take-all hanya untuk #1, entry ini layak bertarung di dev heats dan punya peluang masuk 500 besar final, tapi bukan favorit juara. Penilaian ini adalah opini tester, bukan pengulangan klaim builder — dan sesuai aturan berdiri, ini BUKAN veto: entry tetap layak submit.

---

## DAFTAR CACAT

1. **[Minor — proses] Working tree kotor: `BUILD_REPORT.md` berubah setelah commit `ebaf413`.** `git status` (sebelum flag execution-risk) menunjukkan `M BUILD_REPORT.md`. Artinya laporan yang diuji di working copy belum tentu sama dengan yang tersimpan di commit yang akan di-submit. Bukan file yang dinilai grader (`main.py`, `LICENSE`, `README.md` sudah ter-commit dan bersih), tapi sebelum submit harus di-commit agar keadaan repo = keadaan yang diuji. **Bukan blocker submit.**
2. **[Minor — klaim tak terverifikasi] "Hard limit 40/bounty".** `competition.yaml` menulis `max_total: null`; angka 40 tidak muncul di RULES.txt maupun competition.yaml. Kemungkinan berasal dari respons API kuota, tapi tester tidak dapat memverifikasinya dari kit. **Bukan cacat entry.**
3. **[Minor — klaim tak terverifikasi] Kuota submit ("can_submit=true, day cap 5/5, hard limit 40/40, entries_made 0, fee null, terverifikasi 2 Des 10:17 WIB").** Ini klaim hasil panggilan API yang tidak bisa diverifikasi ulang dari repo/kit; isinya konsisten dengan §46 judge-briefs.md. Kuota dapat berubah — **wajib dicek ulang saat submit**. **Bukan cacat entry.**
4. **[Minor — klaim tak terverifikasi] "R1 judged 1 Des 22:53:02Z (1.857 ranked)".** Tidak ada di RULES.txt/competition.yaml (kit hanya menyebut "Next round: 2026-12-02T06:54:01.333Z"); sumbernya pasti API rounds. Konsisten dengan §46 judge-briefs.md. **Bukan cacat entry.**
5. **[Catatan — batas uji] Fixed texts house tersegel.** Tidak dapat diperiksa apakah entry byte-identik dengan salah satu dari 3 anchor/3 rung. Risiko dinilai nihil (kalimat orisinal). Bukan cacat.
6. **[Catatan — langkah berikut, bukan cacat] Repo remote `financehubmanager/one-star-earth` belum dibuat;** badge "live", About GitHub (homepage + topic `makefun`), push, bundle, dan submit masih menunggu — semuanya sudah dicatat builder di BUILD_REPORT.md §6 sebagai langkah berikut.

**Total: 0 cacat blocker, 4 cacat minor (1 proses + 3 klaim tak terverifikasi dari kit), 2 catatan.**

---

## VERDICT AKHIR: **LAYAK SUBMIT**

**Alasan:** program deterministik byte-identik pada 2 run (sha256 `c474a8a8d725b5b601fe07ec71d938d5923fdec0c4da17c134dba8b1c409c090`, cocok dengan klaim builder); gate lolos semua (93 karakter, satu baris, UTF-8/ASCII valid, bukan whitespace, mode 0644); `main.py` stdlib saja tanpa network/clock/random/env dan menulis persis baris yang diklaim; kriteria juri dikutip berurutan dan kata per kata sama dengan RULES.txt; kelengkapan repo terpenuhi (README 3 badge + referral `eadefpex`, LICENSE MIT, `.makefun/owner.json` wallet cocok, 12 kandidat semuanya 1–159 karakter dengan panjang klaim terverifikasi benar); orisinalitas bersih — nol kata konten bersama dan nol substring verbatim dengan ketiga referensi top rank. Keempat cacat minor di atas tidak menyentuh validitas entry dan tidak menghalangi submit.

**Syarat sebelum submit (dari tester):** (a) commit `BUILD_REPORT.md` yang masih kotor agar commit yang di-submit = keadaan yang diuji; (b) cek ulang kuota `can_submit` saat submit karena klaim kuota tidak dapat diverifikasi dari kit dan dapat berubah; (c) ingat R2 cutoff 13:54 WIB hari ini — submit sebelum itu agar entry dihitung mulai R2. Penilaian jujur tester (k2=3, k5=3) dicatat sebagai kelemahan entry, bukan sebagai alasan menahan submit.
