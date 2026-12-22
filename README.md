# SOPHIA · Ancient Philosophy Study · صوفيا · دراسة الفلسفة القديمة

A bilingual (English / Arabic) study website on ancient philosophy, from the Presocratics to the Stoics, and how the Church Fathers, the Islamic world and medieval Europe received it. Built from the course "Ancient and Medieval Philosophy for Servants".

- `index.html` – the whole site (open it in a browser)
- `pdf/`, `cov/` – the library: course lectures, handouts and articles, with cover thumbnails
- `src/` – sources: `shell.html` (layout, styles, scripts), `c/*.html` (lessons: English, then `<!--AR-->`, then Arabic), `build.py` (assembles `index.html`)

Rebuild: edit the sources, then run `python3 src/build.py` (paths inside point to the build folder; adjust `B` as needed).

Features: 3 interactive pages (Enter the Cave, Talk with Socrates, Council of the Philosophers; content in `src/extras.py`), 17 lessons with quizzes, timeline, quotations wall, glossary, comparison table, library, search, Arabic tab, font controls, day/night mode, back/forward buttons.
