# STYX Blackwall

A display font built on three monolines, with Latin, Greek, Cyrillic, Japanese
kana and Korean.

![STYX Blackwall](specimen/STYXBlackwall.png)

Drips are controllable through variable axes:

| Axis   | Latin         | Cyrillic      | Greek | Kana                                                      | Hangul                           |
| ------ | ------------- | ------------- | ----- | --------------------------------------------------------- | -------------------------------- |
| `UP01` | U I Y         | И У Ь Ы Њ Џ Ґ |       | オ カ キ サ シ セ ソ ト ノ ヒ ホ メ, い か は よ れ       | ㅏ ㅓ ㅣ ㅑ ㅕ                   |
| `UP02` | N H L K J W X | Ч Ж Ш Ц Щ Ю Ф | Ψ     | ウ ツ ナ ネ リ レ ロ ン ヰ, け し す せ に ね ほ も り わ | ㅏ ㅓ ㅣ ㅑ ㅕ                   |
| `DN01` | T M K F X     | П Г Ж Ц Ф Ґ   | Ψ     | ト ヰ, に れ                                              | ㅏ ㅓ ㅣ ㅔ ㅐ ㅑ ㅕ ㅖ ㅒ ㅜ    |
| `DN02` | H P N         | Л Ч Щ Њ Ђ     |       | キ ホ, ね ほ わ                                           | ㅏ ㅓ ㅣ ㅔ ㅐ ㅑ ㅕ ㅖ ㅒ ㅜ    |
| `DN03` | R I Y         | И Я Ы Ю Џ Ћ   |       | イ ネ, け は                                              | ㅏ ㅓ ㅣ ㅔ ㅐ ㅑ ㅕ ㅖ ㅒ ㅜ ㅠ |
| `DIAG` | A V           | Љ             | Λ     | ん                                                        |                                  |

## Build

```sh
pip install -r requirements.txt
python scripts/build.py
```

## License

SIL Open Font License 1.1, see `OFL.txt`.
