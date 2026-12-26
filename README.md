# Seven updates

Holds one signed settings file for Seven, by Kai, once the first update is published:

- `pack.json`: the update (text, colours, feature order, button lists, number tables). It is data, never code.
- `pack.sig`: its signature. Seven ignores the file if the signature does not match.

Seven reads these two files at most once each time a game opens. It sends nothing about the person, phone or game.

## Publish from a phone

1. In the GitHub website or app, open `pack.json` on `main` (the first time, create it).
2. Make your change and raise `"pack"` by one.
3. Commit to `main`.
4. Open **Actions** and wait for **Sign pack** to turn green. Then wait about 5 minutes and, in a game, use
   Saves > Options > Check now. Close and open the panel to see the change.

Red instead of green: nothing was signed and phones keep the last good pack. Open the run, read the message, fix
`pack.json` and commit again. Never edit `pack.sig` yourself.

## Undo

Open the history of `pack.json`, copy the old content you want, paste it over the current file, set `"pack"` to a
number **higher** than the current one, and commit. A lower or repeated number is refused.

## Signing

The private key is the Actions secret `UPDATE_KEY_PEM` (Settings > Secrets and variables > Actions). `key.pub`, if
present, holds the matching public key; a secret that does not match it signs nothing. `check.py` catches common
mistakes, not every one: Seven checks the whole pack again and refuses what it does not accept.

## What never goes in

Never add to this repository: signing keys or any other key or password, IPAs, dylibs or debs, Seven's source code,
game files or dumps, or anything personal. It is public and git keeps history. If the private key ever gets in,
make a new one and a new build.
