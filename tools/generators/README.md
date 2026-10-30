# Generators

Python scripts that produced the V6 material. Keep them so any session can regenerate or update the documents instead of editing large files by hand.

| Folder | Builds | Main inputs |
|---|---|---|
| `guide/` | `Home_Advisor_Capstone_Guide_V6_PT.html` and `_EN.html` (`python3 engine.py en pt`) | V5 HTML guides as the base, `content_en.py` / `content_pt.py`, the agent file, the test catalog CSV |
| `decks/` | Build Brief V6 and Technical Solution V6 (`edit_bb.py`, `edit_ts.py`, editing the unzipped V5 decks; `deckedit.py` and `common.py` are helpers) | V5 `.pptx` decks |
| `hub/` | `index.html` and `tools/github/` (issues and `setup_tasks.sh`) (`python3 build.py`) | `tasks.py` = single list of tasks |
| `tests/` | the three Testing Center CSVs (`python3 tests_gen.py`) | seed data facts written in the script |

| `usecase/` | `Home_Advisor_Capstone_Use_Case.html` (`python3 build_usecase.py`) | `kpis.py` = **single source of the KPI numbers** (today, 3, 6, 12 months; measured vs assumption), `kpi_section.py`, `svgart.py` |
| `decks/edit_v7.py` | Technical Solution V7 (`python3 edit_v7.py v7_struct.pptx out.pptx`) | `v7_struct.pptx` = V6 with `slide10.xml` duplicated twice by the pptx skill's `add_slide.py` (deck slides 13 and 14); reads `usecase/kpis.py` |

| `decks/edit_bb_v7.py` | Build Brief V7 (`python3 edit_bb_v7.py "Build Brief ... V6.pptx" out.pptx`); `--logo-only in out` adds the Salesforce logo to a deck's title slide | Build Brief V6, `assets/salesforce_logo.png` (from the official Build Brief Template), `usecase/kpis.py` |
| `guide/build_v7.py` | `Home_Advisor_Capstone_Guide_V7.html`, one bilingual file with PT/EN toggle | the two V6 guides, `HomeAdvisor_revised.agent` (username masked), `usecase/kpi_section.py` |

Notes:
- Change a KPI number only in `usecase/kpis.py`, then rebuild the use case page and the V7 deck.
- Paths inside the scripts point to the Claude chat sandbox (`/sessions/.../mnt/Seattle Capstone/`). Change `ROOT`/`OUT` to your folder before running them elsewhere.
- `guide/engine.py` reads the V5 guides from the root of the iCloud copy; in the repo they are in `05 Previous Versions/`.
- `guide/engine.py` reads `HomeAdvisor_revised.agent` from the iCloud copy and replaces the sandbox username with the placeholder before writing.
- Decks need the skill helper `add_slide.py` (Claude chat) to insert the extra slide in the technical deck.
