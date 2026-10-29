# Generators

Python scripts that produced the V6 material. Keep them so any session can regenerate or update the documents instead of editing large files by hand.

| Folder | Builds | Main inputs |
|---|---|---|
| `guide/` | `Home_Advisor_Capstone_Guide_V6_PT.html` and `_EN.html` (`python3 engine.py en pt`) | V5 HTML guides as the base, `content_en.py` / `content_pt.py`, the agent file, the test catalog CSV |
| `decks/` | Build Brief V6 and Technical Solution V6 (`edit_bb.py`, `edit_ts.py`, editing the unzipped V5 decks; `deckedit.py` and `common.py` are helpers) | V5 `.pptx` decks |
| `hub/` | `index.html` and `tools/github/` (issues and `setup_tasks.sh`) (`python3 build.py`) | `tasks.py` = single list of tasks |
| `tests/` | the three Testing Center CSVs (`python3 tests_gen.py`) | seed data facts written in the script |

Notes:
- Paths inside the scripts point to the Claude chat sandbox (`/sessions/.../mnt/Seattle Capstone/`). Change `ROOT`/`OUT` to your folder before running them elsewhere.
- `guide/engine.py` reads the V5 guides from the root of the iCloud copy; in the repo they are in `05 Previous Versions/`.
- `guide/engine.py` reads `HomeAdvisor_revised.agent` from the iCloud copy and replaces the sandbox username with the placeholder before writing.
- Decks need the skill helper `add_slide.py` (Claude chat) to insert the extra slide in the technical deck.
