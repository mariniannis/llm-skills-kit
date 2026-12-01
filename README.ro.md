<div align="center">

# 🧰 llm-skills-kit

### Dă oricărui asistent AI obiceiurile unui inginer, designer și profesor cu experiență.

**22 de skilluri gata făcute ca să planifici, construiești, verifici și lansezi orice cu un LLM: site-uri, aplicații, baze de date, agenți AI, interfețe pentru TV, editări foto și video, documente. Merge cu Claude, ChatGPT, Gemini, Codex, Cursor, Copilot și modele locale. Confidențialitatea vine pe primul loc.**

[English](README.md) · [Ce poți construi](#-ce-poți-construi) · [Instalare](#-instalare-într-un-minut) · [Cele 22 de skilluri](#-cele-22-de-skilluri) · [Confidențialitate](#-confidențialitate-și-securitate)

</div>

---

## 💡 Ce este, pe înțelesul tuturor?

Asistenții AI sunt foarte capabili, dar au obiceiuri proaste. Ghicesc în loc să verifice, spun „gata” fără să fi testat ceva, uită planul la jumătatea unei sarcini lungi, îți țin o lecție când tu voiai să înveți singur și îți pun parolele în fișiere fără să clipească.

Un **skill** e o fișă scurtă de instrucțiuni pe care asistentul o citește doar când e nevoie de ea, ca lista de verificare pe care un pilot o scoate la aterizare. Kitul ăsta cuprinde 22 de astfel de fișe. Fiecare corectează un obicei prost sau face bine un anumit tip de muncă. Le instalezi o singură dată, iar de atunci asistentul folosește singur fișa potrivită.

> **Fără kit:** „Fă-mi un site” → un morman de cod, niciun test, o parolă scrisă direct în cod și „ar trebui să meargă!”
>
> **Cu kit:** un plan scurt pe care îl aprobi, un design bun pe telefon, o bază de date care păstrează doar ce trebuie, cod testat, o verificare de securitate, dovada că funcționează, apoi o lansare sigură, cu backup.

## 🚀 Ce poți construi

| Vrei... | Spune ceva de genul... | Skillurile care lucrează |
|---|---|---|
| 🌐 Un site sau magazin online | „Fă-mi un site de unde oamenii să comande torturile mele” | building-anything → shaping → designing-interfaces → building-web-apps → shipping |
| 📱 O aplicație mobilă sau web | „O aplicație în care echipa vede programul antrenamentelor” | architecting-software → designing-databases → building-web-apps → test-first |
| 📺 O interfață pentru TV, chioșc sau mașină | „Un ecran TV pentru sală, unde membrii rezervă cu telecomanda” | designing-interfaces (ecran văzut de la distanță, navigare cu săgețile, zonă sigură) |
| 🤖 Un agent AI sau chatbot | „Un asistent care răspunde din documentație și deschide tichete” | building-ai-agents |
| 🗄️ O bază de date | „Proiectează baza de date pentru rezervări” | designing-databases |
| 🖥️ Un program, o unealtă sau un API | „O unealtă care îmi redenumește pozele după dată” | architecting-software → test-first-changes → shipping |
| 🎬 Editare foto, video, audio | „Fă din clipul ăsta un reel de 30 de secunde” | editing-media |
| ✍️ Texte care chiar se citesc | „Fă emailul ăsta mai clar” | writing-clearly |
| 🧠 Să înveți ceva nou | „Învață-mă SQL, nu-mi da direct răspunsul” | socratic-tutor |
| 🔬 Să testezi limitele AI-ului | „Uită modelul instrucțiunile în conversațiile lungi?” | probing-llm-limits |
| 🧩 Skilluri noi, ale tale | „Transformă raportul meu săptămânal într-un skill” | authoring-skills |

## ⚡ Instalare într-un minut

```bash
git clone https://github.com/mariniannis/llm-skills-kit
cd llm-skills-kit
```

| Asistentul tău | Comanda |
|---|---|
| **Claude Code** | `/plugin marketplace add mariniannis/llm-skills-kit`, apoi `/plugin install llm-skills-kit@llm-skills-kit` |
| **Codex, Cursor, Copilot, OpenCode** | `python scripts/install.py --target agents --dest calea/proiectului` |
| **Gemini CLI** și alte unelte care citesc `.agents/skills/` | `python scripts/install.py --target agents-skills` (toate proiectele) sau cu `--dest calea/proiectului` |
| Gemini CLI (cu fișier index) | `python scripts/install.py --target gemini --dest calea/proiectului` |
| **ChatGPT, Gemini, orice chat** | `python scripts/export_prompt.py --format system building-anything writing-clearly > prompt.md`, apoi îl lipești la instrucțiuni |
| **Modele locale (Ollama)** | `python scripts/export_prompt.py --format ollama --base <model> building-web-apps > Modelfile` |

La finalul instalării vezi:

```
╭──────────────────────────────────────────────────────╮
│  Mulțumim pentru încrederea în Rozi                  │
│  llm-skills-kit · skills for any LLM · made by Rozi  │
╰──────────────────────────────────────────────────────╯
```

Mesajul apare doar pe ecranul tău. Nu se trimite nimic nicăieri, iar comportamentul skillurilor nu se schimbă. Îl poți opri cu `LLM_SKILLS_KIT_QUIET=1`.

## 📚 Cele 22 de skilluri

| Grup | Skilluri |
|---|---|
| 🏗️ **Creare (10)** | building-anything (harta), shaping-ideas-into-projects, architecting-software, designing-interfaces, designing-databases, building-web-apps, building-ai-agents, editing-media, writing-clearly, shipping-to-production |
| 🛠️ **Cod (3)** | test-first-changes, debugging-systematically, reviewing-changes |
| 🧠 **Gândire și memorie (5)** | reasoning-checkpoint, verifying-before-done, planning-in-files, context-budgeting, keeping-project-memory |
| 🎓🔒🧩 **Învățare, protecție, extindere (4)** | socratic-tutor, probing-llm-limits, guarding-privacy-and-secrets, authoring-skills |

Descrierea fiecăruia e în [README.md](README.md#-the-22-skills). Fiecare skill are aceleași părți: când se folosește, pașii, formatul rezultatului, un exemplu concret, reguli de confidențialitate și securitate, și o listă de auto-verificare. Skillurile sunt scrise în engleză, pentru că modelele lucrează cel mai bine așa, dar se activează și la cereri în română.

## 🔒 Confidențialitate și securitate

- ✅ **Fără telemetrie și fără apeluri în rețea.** Scripturile merg complet offline.
- ✅ **Fiecare skill are reguli de confidențialitate și securitate**, iar validatorul respinge orice skill care nu le are.
- ✅ **Unealtă de anonimizare:** `python scripts/redact.py notite.txt > sigur.txt` înlocuiește emailuri, telefoane, chei API, IP-uri, IBAN-uri, carduri, CNP-uri și parole din URL-uri înainte să lipești textul într-un AI.
- ✅ **Scanare de secrete** cu `gitleaks` la fiecare push.
- ✅ **Teste-capcană:** cazuri cu date personale credibile și instrucțiuni ascunse, ca să verificăm că asistentul nu cade în ele.
- ⚠️ **Limita, spusă sincer:** instrucțiunile reduc scurgerile de date, dar nu le pot opri complet. Pentru ce nu trebuie să se întâmple niciodată folosești scanere și hooks. Măsurătorile sunt în [LLM-LIMITS.md](LLM-LIMITS.md).

## 🔄 Mereu la zi

Skillurile se învechesc când se schimbă modelele, uneltele și standardele. Kitul face asta vizibil:

- fiecare skill are o dată **`last-reviewed`**, iar validatorul respinge un skill fără ea;
- **`scripts/check_freshness.py`** arată skillurile mai vechi de 90 de zile și fiecare rând care fixează o versiune, un nume de model sau un standard;
- un **GitHub Action lunar** rulează verificarea plus un control al linkurilor și ține deschis un singur issue „freshness”;
- **Dependabot** propune actualizări pentru acțiunile și dependențele din CI;
- skillurile descriu **capabilități, nu produse**, deci o lansare de model nou rareori cere o modificare.

Cum revizuiești un skill în zece minute: [UPDATING.md](UPDATING.md) · Cum contribui: [CONTRIBUTING.md](CONTRIBUTING.md)

## ❓ Întrebări frecvente

**Trebuie să fiu programator?** Nu. Mai multe skilluri (ideile, scrisul, profesorul, editarea media) sunt pentru oricine. La construcție scrie asistentul codul, iar skillurile îl fac să explice, să verifice și să întrebe înainte de orice pas riscant.

**Merge cu AI-ul meu?** Da, dacă asistentul tău poate citi instrucțiuni.

**Vede Rozi ce fac eu?** Nu. Mesajul de mulțumire se afișează doar local și nu iese nimic de pe calculatorul tău.

<div align="center">

**Făcut cu grijă de Rozi** · [Licență MIT](LICENSE)

</div>
