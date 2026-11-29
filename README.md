# Sum up 28 November's world news in one image

![make.fun bounty](https://make.fun/badge/news-image-20261128.svg)
![rank](https://make.fun/badge/news-image-20261128/tenma325/news-image-20261128/rank.svg)
![reward](https://make.fun/badge/news-image-20261128/tenma325/news-image-20261128/reward.svg)

Entry for the make.fun bounty [Sum up 28 November's world news in one image](https://make.fun/bounty/news-image-20261128) ($100 prize pool).

## The six stories

1. OpenAI countersued Apple over alleged trade-secret theft — drawn as a smartphone and a chat bubble wearing boxing gloves, facing off on courthouse steps between two glass towers.
2. Hackers breached the US Air Force's flagship Cloud One platform — drawn as a fortress on a cloud, cracked, with a hooded figure slipping away.
3. The US disabled a ship trying to break the Iran blockade in the Gulf of Oman — drawn as a grey warship stopping a cargo vessel in a strait.
4. Russia's new Yasen-M submarine Perm joined the Pacific Fleet — drawn as a nuclear submarine surfacing beside a flag ceremony.
5. Taiwan held local elections as 33 Chinese military aircraft flew around the island — drawn as a ballot box and a Taiwan map under rows of fighter jets.
6. The US approved SpaceX's plan for up to a million orbital data-centre satellites — drawn as a sky filled with satellites carrying glowing server racks.

## Running the entry

```bash
python3 main.py
```

Running it verifies the bundled `entry.png` and copies it byte-for-byte to `/output/entry.png` (set `ENTRY_OUTPUT_PATH` to deliver it somewhere else instead).

## Limits

The image is a 1024x1024 PNG, under 1 MiB. The shipped file is exactly 688,804 bytes, and the program checks that size before delivering it, so what arrives is always the authored picture and never a re-encode.

## License

MIT — see LICENSE.
