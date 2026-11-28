# Codex Social Channel Skills

Sette skill in italiano per creare, verificare e misurare contenuti per canale. La versione 1.1 include passaggi pratici per account, code, problemi di pubblicazione e decisioni basate su dati nativi. Per il lancio e le decisioni multicanale usa [Codex Social Playbooks](https://github.com/MRJonam91/codex-social-playbooks).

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

Gli strumenti locali usano Python 3.9 o successivo e la libreria standard. L'[analisi YouTube](skills/codex-youtube/references/retention.md) legge una curva da CSV. Il [controllo coda X](skills/codex-x/references/verifica-coda.md) confronta slot, testo, allegati identificati e luogo, con un caso verificato sul campo. Dal repository esegui `python -m unittest discover -s tests -v` per provare entrambi.

[Scenari di verifica](SCENARI.md) · [Fonti e adattamenti](FONTI.md) · [Licenza MIT](LICENSE)
