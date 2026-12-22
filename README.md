# STYX Blackwall

A display font built on three monolines, with Latin, Greek and Cyrillic.

![STYX Blackwall](specimen/STYXBlackwall.png)

Drips are controllable through variable axes:

|        |       |                                 |
| ------ | ----- | ------------------------------- |
| `UP01` | 0–100 | U I Y, И У Ь Ы Њ Џ Ґ            |
| `UP02` | 0–100 | N H L K J W X, Ч Ж Ш Ц Щ Ю Ф, Ψ |
| `DN01` | 0–100 | T M K F X, П Г Ж Ц Ф Ґ, Ψ       |
| `DN02` | 0–100 | H P N, Л Ч Щ Њ Ђ                |
| `DN03` | 0–100 | R I Y, И Я Ы Ю Џ Ћ              |
| `DIAG` | 0–100 | A V, Љ, Λ                       |
| `LONG` | 0–100 | extra length for all            |

## Build

```sh
pip install -r requirements.txt
python scripts/build.py
```

## License

SIL Open Font License 1.1, see `OFL.txt`.
