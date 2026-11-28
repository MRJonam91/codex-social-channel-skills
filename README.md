# Codex Social Channel Skills

Sette skill in italiano per creare, rivedere e misurare contenuti per canale a partire da materiale verificabile. Per il lancio e le decisioni multicanale usa [Codex Social Playbooks](https://github.com/MRJonam91/codex-social-playbooks).

| Skill | Flussi principali |
| --- | --- |
| [codex-instagram](skills/codex-instagram/SKILL.md) | Reel, carosello, Stories, didascalia, profilo e Insights |
| [codex-linkedin](skills/codex-linkedin/SKILL.md) | Post, documenti, profilo, inbox e conversazioni professionali |
| [codex-youtube](skills/codex-youtube/SKILL.md) | Video, Shorts, titolo e miniatura, capitoli e ritenzione |
| [codex-tiktok](skills/codex-tiktok/SKILL.md) | Riprese verticali, AutoCut, tendenze e test |
| [codex-x](skills/codex-x/SKILL.md) | Reperibilità, hashtag, menzioni, luoghi, thread e KPI |
| [codex-threads](skills/codex-threads/SKILL.md) | Tag argomento, conversazioni e test nativi |
| [codex-reddit](skills/codex-reddit/SKILL.md) | Avvio subreddit, regole, flair, post e moderazione |

Clona il repository e copia la cartella della skill desiderata da `skills/` in `.agents/skills/` del progetto o in `~/.agents/skills/` per l'utente. Poi richiamala per nome in Codex. [Documentazione Agent Skills](https://developers.openai.com/codex/skills)

> Usa $codex-x per rivedere questi post locali. Leggi prima il dossier e la coda, poi consegna varianti con parola cercabile, luogo pertinente e una misura per capire se funzionano.

L'analisi YouTube da CSV usa Python 3.9 o successivo e la libreria standard. Dal repository esegui `python -m unittest discover -s tests -v` per verificare il parser su piccoli campioni.

[Fonti e adattamenti](FONTI.md) · [Licenza MIT](LICENSE)
