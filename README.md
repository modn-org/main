# Modn main bucket

This repository is the official `main` bucket of
[Modn](https://github.com/modn-org/modn). It holds the mod package manifests,
the first-party Lua game modules and the official game themes. The bucket
contract is in the Modn wiki:
[Bucket contract v2](https://github.com/modn-org/modn/wiki/Bucket-Contract-v2).

```text
bucket.json
PROVENANCE.md
mods/<game-id>/<package-id>.json
collections/<game-id>/<collection-id>.json
games/<game-id>/module.json
games/<game-id>/module.lua
themes/<game-id>/<theme-id>/
```

`bucket.json` declares bucket contract v2. Each package manifest pins its
archive with BLAKE3 and lists its artifact sources in `sources`. A record lists
either `git` sources or archive sources, never both.

`modn bucket update` downloads `main-bucket.zip` and `main-bucket.zip.minisig`
from the latest release of this repository. The signature is a minisign
signature over the catalog statement: the bucket name and a BLAKE3 digest of
the extracted files. Modn verifies it with the signer key built into Modn and
refuses an unsigned release. A bucket change does not need a Modn release.

Nexus-hosted Cyberpunk 2077 mods have no manifest in this bucket. Install
them from the Mod Manager Download (`nxm://`) link on the Nexus page. Modn
resolves the game from the Cyberpunk module's `nexus_domain` declaration.
It downloads the file with the Nexus API key or the grant in the link.

## Adding a package

Add `mods/<game-id>/<package-id>.json` and a row in `PROVENANCE.md`. Give the
manifest a `summary`, `authors` and `tags`. Write the summary in your own words
and take the authors from the upstream mod. Use the tags that
`.github/scripts/metadata.py` lists for the game; CI refuses any other tag. Add
a `description` when the summary leaves out something a player must know. Open a
pull request. CI packs the bucket and installs it with the modn revision in
`.github/modn-ref`. It checks that `modn search` lists every manifest. It then
runs `modn install main/<game-id>/<package-id> --dry-run` for every package
against a fake installation, so each dependency and version requirement must
resolve. Give the manifest a `checkver` block, so that [the update
workflow](#automatic-updates) follows its upstream. Use an `https` source for a
GitHub release asset. A `github-release` source calls the GitHub API on every
install, and GitHub limits those calls for each IP address. A new game needs
its installation marker in `GAME_MARKERS` in `.github/scripts/validate.py`.
`selftest.py` checks that validation rejects a future host API, a missing
dependency and an unsatisfied version requirement. It also checks where the
Valheim module places the files of synthetic packages, which `layouts.py` lists.

The bucket holds no Valheim mods. The Valheim module names the Thunderstore
community of the game, so that Modn can install mods from there.

The ZIP bytes repeat for the same Python and zlib build. Other zlib builds can
compress differently, so only CI publishes the release ZIP.

## Collections

A collection is a curated list of mods of one game. Each game has two:

- `featured` sets the mods and the order of the Featured view in Modn Desktop.
- `essentials` lists the frameworks that most mods of the game need. It is the
  only collection that sets `suggest_on_first_install`. Modn Desktop then offers
  it once, on the game's first install.

A player can install a whole collection in one click, so list only mods that
make sense together. CI refuses a game without both collections and a
collection that lists a mod this bucket does not publish.

## Themes

`themes/<game-id>/<theme-id>/` holds `theme.json`, `theme.css`, optional
`theme.<variant>.css` files and `assets/`. The contract is in the Modn wiki:
[Game themes](https://github.com/modn-org/modn/wiki/Game-Themes).
CI runs `modn theme check` on every theme. The official themes are:

- Balatro: `themes/balatro/ante-up/`, with the variants `small-blind` and
  `boss-blind`. `.github/scripts/balatro_theme_art.py` generates its art.
- Cyberpunk 2077: `themes/cyberpunk-2077/night-city/`, with the variants `neon`
  and `noir`.

Theme text uses LF line endings and PNG and WOFF2 assets are binary, because
the theme digest covers file bytes. `.gitattributes` enforces both.

## Game modules

Each `module.json` declares the host API version (`api_version`) that its
module needs. Bucket contract v2 uses host API 3. A Modn that does not support
that version refuses the whole bucket, and `modn bucket update` keeps the
previous copy. Change `api_version` only after Modn `main` supports the new
version. Then update `.github/modn-ref`.

API 3 adds an optional `content_root`: a safe relative path below `%APPDATA%`
where a game keeps its mods. Balatro declares `Balatro/Mods`, so its packages
plan files under the content root, and scan and doctor report content-root
entries separately from the game root. An API 3 module without `content_root`
keeps the game-root behavior.

The optional `min_modn_version` declares a minimum Modn release as a complete
semantic version, without operators or wildcards. Cyberpunk requires Modn
0.10.0 for its `nexus_domain` declaration; the earlier 0.3.0 requirement was
for REDmod `json-object` validation. Clients with this feature report the
required and running versions. Released Modn 0.2.0 refuses the unknown field.
Balatro declares 0.4.0 for its content root. Signed releases need Modn 0.5.0:
earlier releases cannot verify `main-bucket.zip.minisig`. The `stores` and
`launch` fields need Modn 0.6.0: earlier releases refuse them as unknown fields.
`.github/modn-ref` pins the current Modn `main` commit, which supports bucket
contract v2 and host API 3.

The Cyberpunk module declares `nexus_domain` `cyberpunk2077` and REDmod
`deploy` (module 0.5.0). Modn reads `nexus_domain` to resolve direct `nxm://`
links for the game and `deploy` to run `tools/redmod/bin/redMod.exe deploy`
through `modn deploy`, with `r6/cache/modded` as its output; Lua never receives
either. `mods/` is the tool's input directory. Do not declare it as a deploy
output, because Modn refuses an output that overlaps a manager-owned file.
The `deploy` declaration needs Modn 0.9.0 or later. Modn 0.9.0 and earlier
refuse `nexus_domain` as unknown, so the module requires Modn 0.10.0.

The Valheim module declares `providers` with the Thunderstore community of the
game. Modn 0.11.0 and earlier refuse that field as unknown, so the module
requires Modn 0.12.0. The module installs the mod loader BepInEx from its
Thunderstore package. It places the files of a mod by the folder rules that
Thunderstore mod managers share. Libraries and their files go below a folder
with the names of the libraries, and settings go to `BepInEx/config`. A package
with programs or with files for `valheim_Data` is refused.

`settings` names the folders where the player or the game may change files.
Modn leaves a changed file there in place and stops managing it. An unchanged
file still follows its mod. Modn 0.11.0 and earlier refuse this field too.

## Automatic updates

`.github/workflows/autoupdate.yml` runs each day and on demand. It checks the
upstream GitHub repository of every manifest and opens one pull request, on the
branch `autoupdate/manifests`, with one commit for each update. A maintainer
reviews and merges it. Players get the updates with the next
[release](#releasing).

The `checkver` block of a manifest tells the workflow what to follow:

| Kind | Use it when | New version |
| --- | --- | --- |
| `github-release` | the author publishes an archive in GitHub releases | the release tag |
| `git-tag` | the author tags each version | the highest stable tag |
| `git` | the author does not tag, or the tags are behind the mod | the version in the mod's own files |

For `git`, new commits alone are not an update. The workflow finds the JSON,
Lua or TOML file that declares the recorded version and waits until that file
declares a new one. `modn catalog checkver --update` on its own writes
`git.<commit>` as the version, and it refuses an `https` source. Use the script
below instead. It reads the `https` URL of a GitHub release asset as a
`github-release` selector and writes the new version back as `https`.

The workflow holds an update back, and says why in the pull request and the run
summary, when the new commit does not descend from the pinned one, when it finds
no version, or when the pinned Modn cannot download and plan the new version. A
failed check, such as an asset that `asset_pattern` no longer matches, makes the
run fail after it opens the pull request. The other packages still update.

GitHub holds the CI run of a pull request that a workflow opened. Approve the
run on the pull request page to start it.

The workflow does not change dependencies or descriptions. Check them in the
review. It stops updating the branch while the branch has a commit from a
person, so you can add a fix there.

A repository admin must turn on "Allow GitHub Actions to create and approve pull
requests" in Settings > Actions > General. To run the same update locally in a
clean checkout, sign in with `gh` and use the two builds from
[Releasing](#releasing). The script commits to the current branch:

```sh
python .github/scripts/autoupdate.py . path/to/modn path/to/sign_catalog summary.md
```

## Releasing

Push a tag `vYYYY.MM.DD` from `main` (add `.N` for a second release on the
same day). CI validates the tagged commit. It then computes the catalog
statement with Modn's `catalog_digest` example and signs it with minisign. The
secret key and its password are the `MINISIGN_SECRET_KEY` and
`MINISIGN_PASSWORD` Actions secrets. A production build of the pinned Modn must
accept the signed ZIP before CI publishes `main-bucket.zip` and
`main-bucket.zip.minisig`. Signing and publishing are maintainer steps.

Pull requests never use the secrets. Validation signs a copy of the ZIP with an
ephemeral key, so it needs a modn build with the `test-main-key` feature and
the `sign_catalog` example. Run the checks locally from a modn checkout:

```sh
cargo build --locked -p modn-cli --features modn-core/test-main-key
cargo build --locked -p modn-core --example sign_catalog
python .github/scripts/validate.py . path/to/modn path/to/sign_catalog dist
python .github/scripts/selftest.py . path/to/modn path/to/sign_catalog
```
