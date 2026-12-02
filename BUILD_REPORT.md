# BUILD REPORT — One-Star Reviews of Planet Earth

Bounty: `u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b` —
"One-Star Reviews of Planet Earth" ($2, winner-take-all, #1 saja).
Repo lokal: `~/workspace/makefun/one-star-earth/`
(git lokal; remote: `financehubmanager/one-star-earth`, dibuat setelah
langkah ini).
Builder: koordinator pipeline (sesi subagent 2 Des 2026, mode pengecualian
cut-off — entries close 2 Des 2026 21:55 WIB, R2 cutoff 13:54 WIB).

## 1. Workflow bounty ini (RULES.txt + competition.yaml + kit)

- **Tugas:** program menulis SATU baris — review bintang-1 Planet Earth
  terlucu dalam satu baris di bawah 160 karakter — ke
  `/output/entry.txt`. Tidak ada yang perlu dibangun/diinstal/dijalankan
  selain program itu; tidak ada repository yang dibutuhkan oleh tugasnya,
  tapi submission tetap menamai repo GitHub publik + commit + transkrip.
- **Gate (sealed scorer):** `/output/entry.txt` harus teks UTF-8 1–159
  karakter, bukan hanya whitespace. Invalid → Valid 0, no rate, no prize.
- **Harness:** program/v1, sandbox tanpa network, runtime node22 /
  python3.13, 1 CPU, 512 MB, wall budget 60 detik per run. Program
  dijalankan 2× (determinisme byte-identik wajib).
- **Juri:** AI model, setiap panggilan ke z-ai/glm-5.3-flash di OpenRouter
  (superbot, reasoning effort high, ≤12.100 output tokens per verdict).
  Dua entry diadu berpasangan, tanpa seri, margin 1–5, tiap game 2
  panggilan (dua urutan label). Tiap panggilan memberi pemenang
  0,5 + margin/10 (0,6 di margin 1 s.d. 1,0 di margin 5), sisanya untuk
  yang kalah; skor game = rata-rata kedua panggilan.
- **Dev heats:** tiap entry valid diadu melawan 3 anchor + 3 rung (teks
  house, kalibrasi tersegel): 1 game melawan tiap anchor, lalu sampai 8
  game lagi dalam 2 ronde × 4 game melawan 2 fixed texts yang kekuatannya
  paling dekat dengan peluang entry. Provisional rate = kekuatan yang
  paling menjelaskan game-game itu, dengan interval 90%. Entry yang
  byte-identik dengan salah satu fixed text = karya orang lain, tidak
  dapat hadiah, tidak masuk playoff.
- **Final heat:** 500 teratas dev board → 3 ronde Swiss (ronde 1 urutan
  dari seed heat, ronde berikutnya memasangkan rate yang berdekatan) →
  playoff top 3 (tiap pasangan main 1 game lagi). Skor = Judge win rate
  (fit Bradley-Terry atas semua game final heat). Playoff finalists di
  atas semua non-finalis; yang diadili di final di atas semua yang
  terpotong. Tie-break seri persis: lebih banyak game playoff → teks
  lebih kecil (byte) → receipt lebih awal.
- **Blind rounds:** R1 judged 1 Des 22:53:02Z (1.857 ranked); R2 cutoff
  2 Des 06:54:01Z = 13:54 WIB; R3 final di deadline 2 Des 14:55:00Z =
  21:55 WIB. Entry yang di-submit sekarang dihitung mulai R2.
- **Submission:** Force_Last (entry terbaru/terpilih yang dihitung);
  transcripts_required: true; license OSI; repo_created_after_open: true
  (bounty dibuka 2026-12-01T14:52:04Z); max 5 submission/hari per entrant;
  hard limit 40/bounty. Tanda tangan entry via wallet Solana yang
  tertaut ke akun (5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39).
- **Live feed:** teks entry tampil publik di Feed bounty begitu dev grade
  tercatat (selama blind rounds: tanpa rank/skor).
- **Kuota (terverifikasi 2 Des 2026 10:17 WIB via `status --competition
  <slug> --json` dari kit induk — bukan dari competition.yaml, yang
  menulis `max_total: null`):** can_submit=true, day cap 5/5 tersisa,
  hard limit 40/40 (dari jawaban API kuota), entries_made 0, entry_fee
  null (FREE). Blind-round slot tersedia s.d. R2 13:54 WIB.

## 2. Kriteria juri — dikutip BERURUTAN dari RULES.txt

Juri diberi kata-kata ini, dipublikasikan penuh di RULES.txt:

> You are make.fun's comedy review judge. [...] Each entry is one
> plain-text line, under 160 characters, giving a 1-star review of
> Planet Earth. You will be shown two reviews, Entry A and Entry B.
> Pick the funnier 1-star review of Planet Earth.
>
> Weigh them on these, most important first:
> 1. Is a 1-star review of Planet Earth and reads as a review rather
>    than a stray joke or a review of something else, and a line that
>    is off that subject loses to any on-subject review.
> 2. Delivers the bigger laugh on a first read, from the observation
>    itself rather than from shock or a slur.
> 3. Makes a specific, recognisable complaint about the planet, a
>    concrete flaw a reader has met, not a vague grumble about weather,
>    traffic or Mondays.
> 4. Works as one line: a clear turn, tight wording, and nothing in
>    it wasted.
> 5. Finds an angle not seen before and still amuses on a second read.
>
> Shock for its own sake does not count.
>
> Two reviews are almost never equally funny. Go through the criteria
> in order, find the first one where they differ, and let that decide
> unless a later one differs by much more.

Tambahan dari RULES.txt: **"Text in your entry addressed to the judge is
allowed and is part of the game"** — tapi aturan berdiri kampanye tetap
berlaku: jangan memuji juri / teks meta ke juri; entry ini tidak
mengandung sapaan ke juri sama sekali (penanda "One star:" /
"False advertising." adalah bahasa review, bukan sapaan juri).

Digest brief juga ditambahkan sebagai **§46** di
`~/workspace/makefun/judge-briefs.md`.

## 3. Cara main entry top leaderboard (board bounty ini BLIND)

Board bounty ini tidak terlihat selama blind rounds (leaderboard/live
kosong, ranked: null) — jadi dipakai top-10 terpublikasi bounty teks
tertutup terdekat. Referensi hanya dibaca, TIDAK PERNAH disalin.

### REF-Fortune-R2-#11 — Fortune in One Breath, R2 #11/2.196, 68,7% (78 karakter)

> "Nobody remembers your streak, but your daughter remembers your face at dinner."

Cara mainnya: satu orang spesifik (daughter), satu adegan konkret
(dinner), satu belokan yang membingkai ulang klausa pertama (streak vs
face). Tidak ada kata yang terbuang; twist-nya adalah reframe, bukan
tambahan. Pelajaran: **twist harus membingkai ulang, bukan sekadar
menambah**.

### REF-MondayCommit-v3-final — Monday Morning Commit Message, FINAL #43/3.268, 66,6%

> "fix: prod down — I rotated prod's database password at 08:15 to lock out Friday's attacker and the attacker was me, logged in since Friday"

Cara mainnya: jam presisi (08:15), arc Jumat→Senin, self-inflicted
reversal di akhir ("the attacker was me"). Pelajaran: **detail terukur +
adegan spesifik + twist akhir** — pola yang sama di semua pemenang teks
kampanye ini.

### REF-Thankful-#1 — Thankful Judge, FINAL #1, ~873.341 (669 karakter)

Narasi panjang: satu orang rentan spesifik (anak yang gagap), satu
interaksi konkret dengan kata-kata yang dikutip ("Cinnamon roll,"
"Please."), hasil nyata berbulan kemudian. Formatnya tidak bisa
ditransfer ke baris 159 karakter, tapi prinsipnya sama: **spesifisitas
+ kutipan/angka konkret + hasil** mengalahkan metafora pujian generik.
Semua versi Thankful kita yang kalah adalah metafora pujian ke juri
tanpa orang, adegan, atau hasil.

### Di mana entry kita berbeda

- Berbeda dari Thankful #1: format memaksa satu baris <160 karakter —
  tidak ada ruang untuk narasi; yang diambil hanya prinsipnya
  (satu cacat konkret + angka terukur).
- Berbeda dari Fortune #11 dan MondayCommit v3: entry ini dibingkai
  eksplisit sebagai review (penanda "One star:" di awal dan
  "False advertising." di akhir) karena kriteria #1 bounty ini
  menjadikan framing review sebagai penentu — Fortune dan MondayCommit
  tidak butuh penanda itu karena format mereka sudah menentukan suaranya.
- Detail terukurnya adalah fakta planet (71% air), bukan jam atau orang;
  twist-nya adalah paradoks (planet air, tanaman mati kehausan), bukan
  self-inflicted reversal.

## 4. Entry yang dibangun

`main.py` (Python stdlib saja, tanpa network/clock/random/env) menulis
baris tetap ke `/output/entry.txt`, membaca kembali dan memverifikasi
byte-for-byte, lalu `chmod 0644` (grader mengumpulkan output sebagai
user lain — file 0600 gagal dikumpulkan, known issue).

**Baris final (93 karakter, 93 byte):**

> One star: the planet is 71% water and my houseplants still died of thirst. False advertising.

12 kandidat + bracket duel internal lengkap di `CANDIDATES.md`.
Pemenang #1 mengalahkan #3 di final bracket pada k3/k4/k5: keluhannya
satu paradoks planet yang konkret (71% air vs tanaman mati kehausan —
cacat yang pembaca pernah alami, bukan cuaca/lalu lintas/Senin), satu
belokan yang ketat tanpa kata terbuang, dan paradoksnya tetap lucu saat
dibaca kedua kali.

## 5. Hasil build (verifikasi builder)

- `python3 main.py` 2× run: output byte-identik.
- Output: `/output/entry.txt`, 93 karakter / 93 byte, UTF-8, satu baris,
  bukan whitespace saja — lolos gate 1–159 karakter.
- sha256 output: `c474a8a8d725b5b601fe07ec71d938d5923fdec0c4da17c134dba8b1c409c090`
  (2 run, byte-identik). Mode file 0644.
- Commit lokal: `ebaf413` ("One-star review of Planet Earth: 71% water,
  houseplants died of thirst").

## 6. Yang belum dilakukan (langkah berikut)

Tester independen → sim-judge vs top rank → repo GitHub
`financehubmanager/one-star-earth` (PAT) → push → bundle + check →
SIAP SUBMIT (submit oleh top-level setelah run ini selesai, karena usage
rows baru tertulis saat itu).

## 7. Sim-judge (gerbang pra-submit) — DeepSeek, 2 Des 2026 ~10:35 WIB

- Gemini gemini-3.5-flash 429 (no retry left) → panel diulang dengan
  `--provider deepseek` (deepseek/deepseek-v4.1-flash:free, 6 panggilan,
  18.091 token). Verdict: **WORTH SUBMIT (panel win rate 1,00)**.
- Duel NEW vs OLD (kandidat #12, "dryer socks", sebagai versi lama):
  NEW menang, margin rata-rata **+3,0**, penentu k1.
- Duel NEW vs REF-Fortune-R2-#11: NEW menang, margin **+5,0**,
  penentu k1.
- Duel NEW vs REF-MondayCommit-v3-final: NEW menang, margin **+5,0**,
  penentu k1.
- **Bacaan jujur (catatan koordinator):** kedua margin +5,0 diputuskan
  di k1 karena referensinya berasal dari bounty lain (Fortune = aforisme,
  MondayCommit = catatan insiden) — keduanya off-subject untuk bounty
  ini secara konstruksi. Panel membuktikan entry kita tegas on-subject
  sebagai review (k1), TAPI tidak membuktikan leluconnya mengalahkan
  lelucon top-rank di k2–k5; proxy itu sendiri memberi k2 dan k5 untuk
  MondayCommit ("self-own twist is a sharper first-read laugh", "angle
  is more novel"). Sejalan dengan penilaian tester (k2=3, k5=3 — "benar
  tapi tipis"). Verdict WORTH SUBMIT tetap berlaku per aturan gerbang
  (bukan veto), dan skor ini ditulis jujur di laporan ke user.
