# Official `main` bucket provenance

Evidence for each package in the official bucket. The Cyberpunk 2077 entries
were inspected 2026-10-31 and 2026-11-07, and the Balatro entries 2026-11-07.
Modn does not mirror or redistribute any of these archives.

## Sources

- **https**: the original GitHub release asset. Its SHA-256 matches the
  `digest` GitHub publishes for that asset and a fresh download.
- **nexus**: one Nexus Mods file, pinned by `mod_id` and `file_id`. Nexus
  requires a signed-in download, and its authors have not granted Modn
  permission to redistribute. Modn downloads the file with the user's Nexus API
  key (Premium accounts) or the `--nxm` link from the file page (free accounts).

| Package | Version | Source | Upstream |
| --- | --- | --- | --- |
| `red4ext` | 1.31.0 | https | [WopsS/RED4ext](https://github.com/WopsS/RED4ext) |
| `redscript` | 0.5.32 | https | [jac3km4/redscript](https://github.com/jac3km4/redscript) |
| `cet` | 1.38.1 | https | [maximegmd/CyberEngineTweaks](https://github.com/maximegmd/CyberEngineTweaks) |
| `archivexl` | 1.28.6 | https | [psiberx/cp2077-archive-xl](https://github.com/psiberx/cp2077-archive-xl) |
| `tweakxl` | 1.12.0 | https | [psiberx/cp2077-tweak-xl](https://github.com/psiberx/cp2077-tweak-xl) |
| `codeware` | 1.21.2 | https | [psiberx/cp2077-codeware](https://github.com/psiberx/cp2077-codeware) |
| `mod-settings` | 0.2.28 | https | [jackhumbert/mod_settings](https://github.com/jackhumbert/mod_settings) |
| `input-loader` | 0.2.6 | https | [jackhumbert/cyberpunk2077-input-loader](https://github.com/jackhumbert/cyberpunk2077-input-loader) |
| `better-loot-markers` | 1.4.1 | https | [rodikh/BetterLootMarkers-Cyberpunk-mod](https://github.com/rodikh/BetterLootMarkers-Cyberpunk-mod) |
| `equipment-ex` | 1.2.10 | nexus | [Nexus 6945](https://www.nexusmods.com/cyberpunk2077/mods/6945) |
| `browser-extension` | 0.9.7 | nexus | [Nexus 10038](https://www.nexusmods.com/cyberpunk2077/mods/10038) |
| `no-intro-videos` | 0.8 | nexus | [Nexus 533](https://www.nexusmods.com/cyberpunk2077/mods/533) |
| `virtual-atelier` | 1.6.4 | nexus | [Nexus 2987](https://www.nexusmods.com/cyberpunk2077/mods/2987) |
| `all-vanilla-clothes-atelier-store` | 1.0 | nexus | [Nexus 5544](https://www.nexusmods.com/cyberpunk2077/mods/5544) |
| `autoloot` | 3.12.0 | nexus | [Nexus 5202](https://www.nexusmods.com/cyberpunk2077/mods/5202) |
| `clean-voiceovers` | r1 | nexus | [Nexus 15285](https://www.nexusmods.com/cyberpunk2077/mods/15285) |
| `custom-quickslots` | 5.7.1 | nexus | [Nexus 3096](https://www.nexusmods.com/cyberpunk2077/mods/3096) |
| `cyberarms-patch` | 1.5 | nexus | [Nexus 4393](https://www.nexusmods.com/cyberpunk2077/mods/4393) |
| `hd-reworked-project` | 2.0 | nexus | [Nexus 7652](https://www.nexusmods.com/cyberpunk2077/mods/7652) |
| `disclosed-hidden-gems` | 1.1.0 | nexus | [Nexus 29021](https://www.nexusmods.com/cyberpunk2077/mods/29021) |
| `drone-companions` | 1.20 | nexus | [Nexus 4520](https://www.nexusmods.com/cyberpunk2077/mods/4520) |
| `hide-read-shards` | 0.4 | nexus | [Nexus 2820](https://www.nexusmods.com/cyberpunk2077/mods/2820) |
| `limited-hud` | 2.23.1 | nexus | [Nexus 2592](https://www.nexusmods.com/cyberpunk2077/mods/2592) |
| `native-settings-ui` | 1.97 | nexus | [Nexus 3518](https://www.nexusmods.com/cyberpunk2077/mods/3518) |
| `native-settings-ui-side-menu-add-on` | 1.6.0 | nexus | [Nexus 16218](https://www.nexusmods.com/cyberpunk2077/mods/16218) |
| `ping` | 1.4.1 | nexus | [Nexus 34933](https://www.nexusmods.com/cyberpunk2077/mods/34933) |
| `preem-scanner` | 1.0.1a | nexus | [Nexus 9215](https://www.nexusmods.com/cyberpunk2077/mods/9215) |
| `preem-scopes` | 0.17.2 | nexus | [Nexus 10021](https://www.nexusmods.com/cyberpunk2077/mods/10021) |
| `virtual-atelier-delivery` | 1.1.4 | nexus | [Nexus 21482](https://www.nexusmods.com/cyberpunk2077/mods/21482) |
| `virtual-car-dealer` | 2.3.0 | nexus | [Nexus 4454](https://www.nexusmods.com/cyberpunk2077/mods/4454) |
| `weather-probability-rebalance` | 2.10 | nexus | [Nexus 3196](https://www.nexusmods.com/cyberpunk2077/mods/3196) |

On 2026-11-07, eighteen packages were added from the owner's local downloads.
Their SHA-256 values were computed from those files, and each `manual` source
names the exact downloaded filename. Each archive previewed as `reviewable`
with the first-party Cyberpunk policy in a disposable fixture that supplied the
framework markers. They were not installed into a live game in this change.

On 2026-11-24, the 22 `manual` sources became `nexus` sources. Each local
archive was matched to its Nexus file by MD5 through the Nexus API, and its
SHA-256 still matched the record. `cyberarms-patch` now says version 1.5,
because Nexus labels that same file 1.5; the record said 1.4.2.

The Cyber Engine Tweaks and Input Loader GitHub assets are byte-identical to
their Nexus files. The BetterLootMarkers GitHub release 1.4.1 is newer than
the Nexus 1.4.0 file that was inspected.
Equipment-EX is published from Nexus because the newest GitHub release, 1.2.7
from 2024, predates game 2.5; 1.2.10 is on Nexus only.

## Declared executables

`redscript` declares `engine/tools/scc.exe`, the script compiler shipped in its
original Windows ZIP. No other package installs an executable.

## Dependencies

Dependencies list what the upstream author documents as required, plus
anything the inspected archive needs to load. Optional integrations are left
out. Nexus requirement tables block automated fetches; the Nexus entries below
were read by the reviewer of this snapshot.

- `cet`: the v1.38.1 README says to install RED4ext first.
- `archivexl`, `tweakxl`, `codeware`: their READMEs require RED4ext 1.31.0+
  and list redscript 0.5.32+ for compatibility. Each ships `.reds` scripts.
  Their manifests declare both as `dependency_versions`.
- `mod-settings`: its README requires RED4ext and redscript. It also ships
  `ModSettings.archive.xl`, which ArchiveXL loads.
- `equipment-ex`: its README requires ArchiveXL, TweakXL, Codeware and
  redscript. Its scripts check for ArchiveXL 1.28.0 and TweakXL 1.12.0, which
  its manifest declares as `dependency_versions`.
- `virtual-atelier`: imports `Codeware.UI` unconditionally and ships an
  `.archive.xl`, so it needs Codeware and ArchiveXL. Its Nexus page also
  requires Mod Settings, which configures it through `@runtimeProperty`
  annotations. Browser Extension, Equipment-EX and Atelier Delivery support
  is `@if(ModuleExists(...))`, so it is optional.
- `browser-extension`: its Nexus page requires redscript, RED4ext and
  Codeware. Its Mod Settings support is conditional.
- `no-intro-videos`: one redscript source file.
- `input-loader`: its README says to install RED4ext first, and its release
  requirements list RED4ext 1.31.0+, which the manifest declares as a
  `dependency_version`.
- `better-loot-markers`: its README requires Cyber Engine Tweaks 1.34.1+, which
  its manifest declares as a `dependency_version`.

The 2026-11-07 packages declare the framework that their inspected layout
needs: redscript for `.reds` sources and hints, ArchiveXL for `.xl` metadata,
TweakXL for `.yaml` tweaks, Input Loader for `r6/input` XML, and CET for CET
mods. `all-vanilla-clothes-atelier-store` also requires Virtual Atelier.
`disclosed-hidden-gems`, `ping`, `virtual-atelier-delivery` and
`virtual-car-dealer` import Codeware. `virtual-atelier-delivery` requires
Virtual Atelier 1.4.7 or newer, and `native-settings-ui-side-menu-add-on`
requires Native Settings UI. Mod Settings and Native Settings UI integrations
in these archives are conditional and are not declared as dependencies.

No upstream source documents a conflict between these packages, so no manifest
declares `conflicts`.

## Packages not added

The owner's 2026-11-07 download batch also contained packages that the bucket
does not include:

- `Let There Be Flight` 0.3.20 (Nexus 5208) ships
  `red4ext/plugins/let_there_be_flight_uninstall.bat`. Modn blocks it as an
  unapproved executable payload in an unrecognized layout
  (`EXECUTABLE_PAYLOAD`, `UNRECOGNIZED_LAYOUT`).
- `Clean Inventory` 3.4.0 (Nexus 34413) ships
  `r6/scripts/CleanInventory/FRIDGE-COMPATIBILITY.txt`. The redscript layout
  accepts only `.reds` files and recognized documentation names, so the
  preview blocks the whole package with `UNSUPPORTED_CONTENT`.
- `Nearby Auto Loot` 1.1.1 (Nexus 34650) ships
  `r6/scripts/DimaNearbyAutoLoot/CREDITS.txt` and `VERSION.txt`. The same
  redscript document-name rule blocks it with `UNSUPPORTED_CONTENT`.
- `Arasaka Cyberarms` 4.8.1 (Nexus 1099) is a `.rar` file. The bucket contract
  supports ZIP and 7z archives only.
- `ArchiveXL` 1.28.3, `BetterLootMarkers` 1.4.0, `Codeware` 1.21.1 and
  `Mod Settings` 0.2.27 were older copies. The bucket already publishes newer
  current releases, so the older files were not added.

## Compatibility

The ArchiveXL, TweakXL and Codeware READMEs target Cyberpunk 2077 2.5. The CET
and Mod Settings Nexus files are labeled for game 2.5/2.50. On 2026-11-02 all
eleven packages installed, launched and uninstalled on a live Steam
installation that reports game version 3.0.88.46235 (project memory
finding `PM-20261102-ade7fa3a`).

The Input Loader and BetterLootMarkers packages were exercised only in the
disposable fixture below, not on a live installation.

In a disposable fixture, the original thirteen archives install through the
first-party Cyberpunk policy in dependency order: 147 owned files. The eleven
original archives own 137 of them.
Uninstalling in reverse order restores the fixture. The milestone 3 gate
(`apps/modn-cli/tests/milestone_gate.rs`) repeats this through catalog stack
installs, which download the `https` archives, and adds rollback and recovery
checks. It compares the whole tree, directories included: uninstall and
rollback also remove the empty directories that Modn created.

## Balatro

| Package | Version | Source | Upstream | License | Pin |
| --- | --- | --- | --- | --- | --- |
| `lovely` | 0.10.0 | github-release | [ethangreen-dev/lovely-injector](https://github.com/ethangreen-dev/lovely-injector) | MIT | tag `v0.10.0`, asset `lovely-x86_64-pc-windows-msvc.zip`, SHA-256 `7f481f984ab8ee633c90ce18220c88a2da8f93ca86b6c3e3ff70a725c05807ab` |
| `steamodded` | 26.1002.0 | git | [Steamodded/smods](https://github.com/Steamodded/smods) | GPL-3.0 | tag `26.1002.0`, commit `af0fdb1eb2c9e191262c128bc88bbc4da991e12d` |
| `balatro-draft` | 1.0.0dev | git | [thaeta-of-diamonds/Balatro-Draft](https://github.com/thaeta-of-diamonds/Balatro-Draft) | Unspecified | commit `7ae347d055380132ae42a926d6bd8ef0a4abb364` |
| `balatro-multiplayer-api` | 1.0.8 | git | [Balatro-Multiplayer/BalatroMultiplayerAPI](https://github.com/Balatro-Multiplayer/BalatroMultiplayerAPI) | GPL-3.0 | commit `8e106e2feb33d2fd8817a7fe9b0d9f058e9b3500` |
| `balatro-multiplayer-pvp` | 1.0.8 | git | [Balatro-Multiplayer/BalatroMultiplayerPvP](https://github.com/Balatro-Multiplayer/BalatroMultiplayerPvP) | GPL-3.0 | commit `9e54f17178ceea7ec7bf5d96e11d70a8a4f0a8f2` |
| `balatro-plus` | 1.0.2-a | git | [SomeCoder99/balatro-plus](https://github.com/SomeCoder99/balatro-plus) | Unspecified | commit `6ebf7156012481242adc0d9e12537dcf387173f1` |
| `blueprint` | 3.3.3 | git | [stupxd/Blueprint](https://github.com/stupxd/Blueprint) | GPL-3.0 | commit `0d900d8bde09f8685f1e0df823a243bf122f8ea8` |
| `brainstorm` | 1.1.0-alpha | git | [OceanRamen/Brainstorm](https://github.com/OceanRamen/Brainstorm) | MPL-2.0 | commit `9a8fd6a0b9db081087c3359f7fdb9326e58503f9` |
| `card-sleeves` | 1.9.4 | git | [larswijn/CardSleeves](https://github.com/larswijn/CardSleeves) | GPL-3.0 | commit `f655dfc5687c84592dcd558b49e2bd06a61a74eb` |
| `cartomancer` | 4.17.9 | git | [stupxd/Cartomancer](https://github.com/stupxd/Cartomancer) | GPL-3.0 | commit `f328d4684c9e404062cff840b7a8b5e815a61e1f` |
| `debug-plus` | 1.6.0~dev | git | [WilsontheWolf/DebugPlus](https://github.com/WilsontheWolf/DebugPlus) | MPL-2.0 | commit `77e494b68126ef77a2f3c6cea8f025fc577004f9` |
| `dismiss-alert` | 1.0.0 | git | [Breezebuilder/DismissAlert](https://github.com/Breezebuilder/DismissAlert) | GPL-3.0 | commit `391f0d848d8d2ae8739c55d239fa0125b222338b` |
| `fantoms-preview` | 2.5.0 | git | [Fantom-Balatro/Fantoms-Preview](https://github.com/Fantom-Balatro/Fantoms-Preview) | Unspecified | commit `ade1c0d89b80133ca8c569e948fb86c149296c4c` |
| `flush-hotkeys` | 1.0.7 | git | [Agoraaa/FlushHotkeys](https://github.com/Agoraaa/FlushHotkeys) | MIT | commit `2f0a91f31a68934fa4784d4718aa4a5afc583c83` |
| `handy` | 2.0.8 | git | [SleepyG11/HandyBalatro](https://github.com/SleepyG11/HandyBalatro) | GPL-3.0 | commit `3febfc63056062269ded8648273d6cc4987c19f7` |
| `joker-display` | 2.0.9 | git | [nh6574/JokerDisplay](https://github.com/nh6574/JokerDisplay) | GPL-3.0 | commit `6fc0fcaa4768ad2b1fb8c3acfed6268182a06e8c` |
| `joker-evolution` | 1.2.3d | git | [SDM0/Joker-Evolution](https://github.com/SDM0/Joker-Evolution) | Unspecified | commit `0522c57ad6db4de383e1bfc838c5fad0a2acd46b` |
| `malverk` | 1.1.5 | git | [Eremel/Malverk](https://github.com/Eremel/Malverk) | GPL-3.0 | commit `6eebce050a591e80bc4962f30d200a718ac68943` |
| `more-fluff` | 1.9.99999 | git | [notmario/MoreFluff](https://github.com/notmario/MoreFluff) | Unspecified | commit `7743a258c2e9397f11ee54e09499e7d749b1f79f` |
| `saturn` | 0.2.2-E-ALPHA | git | [OceanRamen/Saturn](https://github.com/OceanRamen/Saturn) | GPL-3.0 | commit `f74be8305d871af5ecd3467ab6c88591732d8919` |
| `sculio` | 1.7.7 | git | [crmykybord/Sculio](https://github.com/crmykybord/Sculio) | Unspecified | commit `726891eb7289a3af84c47c82dc0c210efe062afe` |
| `sdm0s-stuff` | 1.7.3a | git | [SDM0/SDM_0-s-Stuff](https://github.com/SDM0/SDM_0-s-Stuff) | Unspecified | commit `3a0e52b671c71911bfd8780a21450db0a94f9b72` |
| `six-suits` | 1.2.1 | git | [Aurelius7309/SixSuits](https://github.com/Aurelius7309/SixSuits) | GPL-3.0 | commit `d2044ee3590d7598cc9e4df6739aa8e3ee4b1258` |
| `stickers-always-shown` | 1.4.0 | git | [SirMaiquis/Balatro-Stickers-Always-Shown](https://github.com/SirMaiquis/Balatro-Stickers-Always-Shown) | MIT | commit `8bc6d74796aee5e78e817591ea42575099519964` |
| `sticky-fingers` | 1.4.1 | git | [eramdam/sticky-fingers](https://github.com/eramdam/sticky-fingers) | Unspecified | commit `4a73d330ccf6c1684d63292148db2745eaf368a6` |
| `system-clock` | 1.7.1 | git | [Breezebuilder/SystemClock](https://github.com/Breezebuilder/SystemClock) | GPL-3.0 | commit `be74324220b42f066309dbb9edbbfd45453435d7` |
| `typist` | 2.3.0 | git | [kasimeka/balatro-typist-mod](https://github.com/kasimeka/balatro-typist-mod) | GPL-3.0 | commit `5aff78725b1e27c0c9c3233e331ff44bc2af0a78` |
| `balatro-stats` | 0.3.0 | git | [jagodben/Balatro-Record-Stats-Mod](https://github.com/jagodben/Balatro-Record-Stats-Mod) | Unspecified | commit `3823684318cf1774e798c6248e98da88b3530b7c` |
| `cardsharp` | 1.0.1 | git | [ErikDombi/Cardsharp](https://github.com/ErikDombi/Cardsharp) | MIT | commit `7f824f02a9bf34846906de968ac59612d4eb7bec` |
| `dealers-choice` | 1.1.0 | git | [mysteryAftermath/dealers-choice](https://github.com/mysteryAftermath/dealers-choice) | GPL-3.0 | commit `f26ae58aa5968e6c930dbebbaa3fb760b0f6a9fe` |
| `go-to-bed-minty` | 1.1.1 | git | [wingedcatgirl/Go-To-Bed--Minty](https://github.com/wingedcatgirl/Go-To-Bed--Minty) | Unspecified | commit `3899f54f00c67a8ffd4191cd3bb07b1ecacc2ac4` |
| `joker-sell-value` | 1.3.0 | git | [OppositeWolf770/JokerSellValue](https://github.com/OppositeWolf770/JokerSellValue) | Unspecified | commit `418806fc7554c20ed29266a991e96e3be483a861` |
| `menthol` | 1.0.1~BETA-20260802 | git | [wingedcatgirl/Menthol](https://github.com/wingedcatgirl/Menthol) | NOASSERTION | commit `84df1e43cb44eefc8c57c0efae120e2580e6d487` |
| `milatro` | 1.1.0 | git | [milankapitein/milatro-mod](https://github.com/milankapitein/milatro-mod) | Unspecified | commit `388996717a45404d0078eaa8ff6345d220dd5d20` |
| `opandoras-box` | 1.0.0 | git | [ohpahn/opandoras-box](https://github.com/ohpahn/opandoras-box) | Unspecified | commit `290101d2b62d7d24b0cb85abb9ac411bb88ec66f` |
| `planet-card-cash-out` | 1.0.0 | git | [antler5/Balatro-Planet-Card-Cash-Out-Mod](https://github.com/antler5/Balatro-Planet-Card-Cash-Out-Mod) | GPL-3.0 | commit `06072e2e36eeaa2a4213c3cbcfbf2f31c5032436` |
| `planet-x` | 0.1.0 | git | [RenSnek/PlanetX](https://github.com/RenSnek/PlanetX) | Unspecified | commit `1e513574e1625bbdc96beff4b738c17d600552aa` |
| `re-unlock-all` | 1.1.2 | git | [wingedcatgirl/re-Unlock-All](https://github.com/wingedcatgirl/re-Unlock-All) | NOASSERTION | commit `3d7a193197a16d3a9dd075dd18bd1c53afc0726b` |
| `simple-fps-display` | 1.0.0 | git | [RakibRyan/simple-fps-display-balatro](https://github.com/RakibRyan/simple-fps-display-balatro) | Unspecified | commit `245cb8408918bb12fb8c48b032a7c3c5fd38d2ab` |
| `spectrum-framework` | 1.0.0~BETA-20250904 | git | [wingedcatgirl/SpectrumFramework](https://github.com/wingedcatgirl/SpectrumFramework) | NOASSERTION | commit `ad536b5e738daaa555bca899377aef183924924b` |
| `faint-disarray` | 0.0.0-redo | git | [overajhe92e/isos-hellishlandfill](https://github.com/overajhe92e/isos-hellishlandfill) | Unspecified | commit `88d78841096b6c3517777ef4df28e2cf8aedbb48` |
| `foresight` | 1.0.0 | git | [ErikDombi/Foresight](https://github.com/ErikDombi/Foresight) | Unspecified | commit `31dabff7deb939c79db92eb054006da01d5d5507` |
| `re-blue-stake` | 0.2.1 | git | [wingedcatgirl/re-Blue-Stake](https://github.com/wingedcatgirl/re-Blue-Stake) | Unspecified | commit `96b52f714219c6a90298b59ac00b2631ac6be7a4` |
| `shop-curator` | 1.2.0 | git | [BaconRollz14/balatro-shop-curator](https://github.com/BaconRollz14/balatro-shop-curator) | Unspecified | commit `7a0ce3df12538ad46ab68cd7cb9945ac0282e4df` |
| `badlatro` | 0.0.1~ALPHA | git | [CrazyCat911/Badlatro](https://github.com/CrazyCat911/Badlatro) | Unspecified | commit `d46ef89dbebc58c6b68c6b54b2e1659245d94933` |
| `balatroman` | 0 | git | [Gahxzafe/I-wanna-be-the-balatroman](https://github.com/Gahxzafe/I-wanna-be-the-balatroman) | Unspecified | commit `6befea90e3c6620007dfae58eeca0de9dfba2930` |
| `left-tags` | 1.2.1 | git | [andy-balatro/Left-Tags](https://github.com/andy-balatro/Left-Tags) | Unspecified | commit `2a596f7e9d5e603d9aa44fb18679eaa463f51692` |
| `plus-joker` | 1.0.0 | git | [msf1zz/plusjoker](https://github.com/msf1zz/plusjoker) | Unspecified | commit `564f4d4f1005e7821628e0974261a3333ad4a866` |
| `lynverse-jokers` | 2.0.0 | git | [AlexyoTheFirst/Lynverse-Jokers](https://github.com/AlexyoTheFirst/Lynverse-Jokers) | Unspecified | commit `7fb73bca58f5fbbf5a8e97a813aa28f42e288305` |
| `math-blinds` | 1.0.0 | git | [Bazinga9000/MathBlinds](https://github.com/Bazinga9000/MathBlinds) | Unspecified | commit `8807e864055b5f1c2f8e5c99c3b0dbde68d7bef8` |
| `survival` | 1.0.0 | git | [Aurelius7309/Survival](https://github.com/Aurelius7309/Survival) | Unspecified | commit `cb3b78cb347111b148646c81f82d72b0a13a45c7` |
| `d6-jokers` | 0.7.22 | git | [GauntletGames-2086/D6-Jokers](https://github.com/GauntletGames-2086/D6-Jokers) | Unspecified | commit `ac2a2ae675aa81525fefefb7d07136b307f7aa9b` |
| `distro` | 1.0.0 | git | [dvrp0/distro](https://github.com/dvrp0/distro) | Unspecified | commit `ecfb89c04be88f43633b88f3ee9f24c50bc7e510` |
| `spectral-recolours` | 1.0.0 | git | [Eremel/SpectralRecolours](https://github.com/Eremel/SpectralRecolours) | Unspecified | commit `e3f6a4d1e008118d32fc570b9796f7c4018a1557` |
| `deluxe-consumables` | 2.0.0 | git | [JeffVi/DX-Tarots](https://github.com/JeffVi/DX-Tarots) | Unspecified | commit `b234ecc8ea4ce1e166940288cefcaeb2b516e350` |
| `balaquints` | 1.1 | git | [Luuumine/BalaQuints](https://github.com/Luuumine/BalaQuints) | Unspecified | commit `cf284d9f0622a59b5e442a8e2621b8e032cd580c` |
| `card-back-injection` | 2.1.1 | git | [Ken-Shi/Balatro_CardBackInjection](https://github.com/Ken-Shi/Balatro_CardBackInjection) | Unspecified | commit `96eea64a8734f243e9004bb138d4f501e487b769` |
| `neow-blessings` | 1.0.0 | git | [kjossul/NeowBlessings](https://github.com/kjossul/NeowBlessings) | Unspecified | commit `51da84d65c42bc63631a12683374e3dd02d7ad9d` |
| `redux-arcanum` | 2.0.3 | git | [jumbocarrot0/Redux-Arcanum](https://github.com/jumbocarrot0/Redux-Arcanum) | Unspecified | commit `45bfdf552d615f4c6ef604111498d322a5a83fbd` |
| `harambes-chosen` | 1.0.1 | git | [JulianDeclercq/harambes-chosen](https://github.com/JulianDeclercq/harambes-chosen) | Unspecified | commit `46443f892f49e53e70cf304d4f1fdb222ccfb6df` |
| `mikas-mod-collection` | 0.13.3 | git | [MikaSchoenmakers/MikasBalatro](https://github.com/MikaSchoenmakers/MikasBalatro) | Unspecified | commit `496ed36cd8c14e31dcee0279b29afc2dd3a7f7fc` |
| `mor-jokers` | 4.0.0 | git | [morpline/morjokers](https://github.com/morpline/morjokers) | Unspecified | commit `1d6514a1c8dd617d18d5d6ee0bb8c6615072d826` |
| `house-of-hearts` | 1.8.2 | git | [plagger7/house-of-hearts](https://github.com/plagger7/house-of-hearts) | Unspecified | commit `791e3c308d982e2340ce5b6e376ae56dd3cf37c1` |
| `date-alive` | 1.4.0a | git | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | Unspecified | commit `6dc6e3b95ab0cffa3d18945e92c198f725347473` |
| `one-too-many-api` | 1.0.0 | git | [RakibRyan/after-five-api](https://github.com/RakibRyan/after-five-api) | Unspecified | commit `4280237dd66a4902479781d3724fa6268465c908` |
| `deck-inversion-challenge-config` | 0.0.0 | git | [tgreenmonkey/Deck-Inversion-Challenge-Konfiguration](https://github.com/tgreenmonkey/Deck-Inversion-Challenge-Konfiguration) | Unspecified | commit `84057c518aa02c306da4d29bf39bbb474f1b7607` |
| `jank-jonklers` | 0.21 | git | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | Unspecified | commit `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` |
| `manual-flip` | 1.0.0 | git | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | Unspecified | commit `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` |
| `starrail-events` | 1.1.0 | git | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | Unspecified | commit `7b39b09f7d8fd8028ac544e3821ca344b4036cca` |
| `balatro-safety` | 1.0.0 | git | [Zei33/balatro-safety-balamod](https://github.com/Zei33/balatro-safety-balamod) | Unspecified | commit `33908ec744c32eacf7674daf3857e75989f072a4` |
| `deselect-all` | 1.0.0 | git | [Zei33/deselect-all-balamod](https://github.com/Zei33/deselect-all-balamod) | Unspecified | commit `5c996fca3196ef5962b0571ffdb85f98d9801a31` |
| `amplified-screen-shake` | 1.0.1 | git | [developerrowan/amplifiedscreenshake](https://github.com/developerrowan/amplifiedscreenshake) | Unspecified | commit `06bd5157fbe72c4aba5a3ed7602d5647d08889e5` |
| `gay` | 0.6.9 | git | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | Unspecified | commit `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` |
| `themed-jokers-retriggered` | 0.1.0 | git | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | Unspecified | commit `4215491dffe2ab17f403f32cfedc7fa32617021c` |
| `date-alive` | 1.4.0a | git | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | Unspecified | commit `6dc6e3b95ab0cffa3d18945e92c198f725347473` |
| `one-too-many-api` | 1.0.0 | git | [RakibRyan/after-five-api](https://github.com/RakibRyan/after-five-api) | Unspecified | commit `4280237dd66a4902479781d3724fa6268465c908` |
| `deck-inversion-challenge-config` | 0.0.0 | git | [tgreenmonkey/Deck-Inversion-Challenge-Konfiguration](https://github.com/tgreenmonkey/Deck-Inversion-Challenge-Konfiguration) | Unspecified | commit `84057c518aa02c306da4d29bf39bbb474f1b7607` |
| `jank-jonklers` | 0.21 | git | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | Unspecified | commit `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` |
| `manual-flip` | 1.0.0 | git | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | Unspecified | commit `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` |
| `starrail-events` | 1.1.0 | git | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | Unspecified | commit `7b39b09f7d8fd8028ac544e3821ca344b4036cca` |
| `balatro-safety` | 1.0.0 | git | [Zei33/balatro-safety-balamod](https://github.com/Zei33/balatro-safety-balamod) | Unspecified | commit `33908ec744c32eacf7674daf3857e75989f072a4` |
| `deselect-all` | 1.0.0 | git | [Zei33/deselect-all-balamod](https://github.com/Zei33/deselect-all-balamod) | Unspecified | commit `5c996fca3196ef5962b0571ffdb85f98d9801a31` |
| `amplified-screen-shake` | 1.0.1 | git | [developerrowan/amplifiedscreenshake](https://github.com/developerrowan/amplifiedscreenshake) | Unspecified | commit `06bd5157fbe72c4aba5a3ed7602d5647d08889e5` |
| `gay` | 0.6.9 | git | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | Unspecified | commit `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` |
| `themed-jokers-retriggered` | 0.1.0 | git | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | Unspecified | commit `4215491dffe2ab17f403f32cfedc7fa32617021c` |
| `d6-jokers` | 0.7.22 | git | [GauntletGames-2086/D6-Jokers](https://github.com/GauntletGames-2086/D6-Jokers) | Unspecified | commit `ac2a2ae675aa81525fefefb7d07136b307f7aa9b` |
| `distro` | 1.0.0 | git | [dvrp0/distro](https://github.com/dvrp0/distro) | Unspecified | commit `ecfb89c04be88f43633b88f3ee9f24c50bc7e510` |
| `spectral-recolours` | 1.0.0 | git | [Eremel/SpectralRecolours](https://github.com/Eremel/SpectralRecolours) | Unspecified | commit `e3f6a4d1e008118d32fc570b9796f7c4018a1557` |
| `deluxe-consumables` | 2.0.0 | git | [JeffVi/DX-Tarots](https://github.com/JeffVi/DX-Tarots) | Unspecified | commit `b234ecc8ea4ce1e166940288cefcaeb2b516e350` |
| `balaquints` | 1.1 | git | [Luuumine/BalaQuints](https://github.com/Luuumine/BalaQuints) | Unspecified | commit `cf284d9f0622a59b5e442a8e2621b8e032cd580c` |
| `card-back-injection` | 2.1.1 | git | [Ken-Shi/Balatro_CardBackInjection](https://github.com/Ken-Shi/Balatro_CardBackInjection) | Unspecified | commit `96eea64a8734f243e9004bb138d4f501e487b769` |
| `neow-blessings` | 1.0.0 | git | [kjossul/NeowBlessings](https://github.com/kjossul/NeowBlessings) | Unspecified | commit `51da84d65c42bc63631a12683374e3dd02d7ad9d` |
| `redux-arcanum` | 2.0.3 | git | [jumbocarrot0/Redux-Arcanum](https://github.com/jumbocarrot0/Redux-Arcanum) | Unspecified | commit `45bfdf552d615f4c6ef604111498d322a5a83fbd` |
| `harambes-chosen` | 1.0.1 | git | [JulianDeclercq/harambes-chosen](https://github.com/JulianDeclercq/harambes-chosen) | Unspecified | commit `46443f892f49e53e70cf304d4f1fdb222ccfb6df` |
| `mikas-mod-collection` | 0.13.3 | git | [MikaSchoenmakers/MikasBalatro](https://github.com/MikaSchoenmakers/MikasBalatro) | Unspecified | commit `496ed36cd8c14e31dcee0279b29afc2dd3a7f7fc` |
| `mor-jokers` | 4.0.0 | git | [morpline/morjokers](https://github.com/morpline/morjokers) | Unspecified | commit `1d6514a1c8dd617d18d5d6ee0bb8c6615072d826` |
| `house-of-hearts` | 1.8.2 | git | [plagger7/house-of-hearts](https://github.com/plagger7/house-of-hearts) | Unspecified | commit `791e3c308d982e2340ce5b6e376ae56dd3cf37c1` |
| `date-alive` | 1.4.0a | git | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | Unspecified | commit `6dc6e3b95ab0cffa3d18945e92c198f725347473` |
| `one-too-many-api` | 1.0.0 | git | [RakibRyan/after-five-api](https://github.com/RakibRyan/after-five-api) | Unspecified | commit `4280237dd66a4902479781d3724fa6268465c908` |
| `deck-inversion-challenge-config` | 0.0.0 | git | [tgreenmonkey/Deck-Inversion-Challenge-Konfiguration](https://github.com/tgreenmonkey/Deck-Inversion-Challenge-Konfiguration) | Unspecified | commit `84057c518aa02c306da4d29bf39bbb474f1b7607` |
| `jank-jonklers` | 0.21 | git | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | Unspecified | commit `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` |
| `manual-flip` | 1.0.0 | git | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | Unspecified | commit `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` |
| `starrail-events` | 1.1.0 | git | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | Unspecified | commit `7b39b09f7d8fd8028ac544e3821ca344b4036cca` |
| `balatro-safety` | 1.0.0 | git | [Zei33/balatro-safety-balamod](https://github.com/Zei33/balatro-safety-balamod) | Unspecified | commit `33908ec744c32eacf7674daf3857e75989f072a4` |
| `deselect-all` | 1.0.0 | git | [Zei33/deselect-all-balamod](https://github.com/Zei33/deselect-all-balamod) | Unspecified | commit `5c996fca3196ef5962b0571ffdb85f98d9801a31` |
| `amplified-screen-shake` | 1.0.1 | git | [developerrowan/amplifiedscreenshake](https://github.com/developerrowan/amplifiedscreenshake) | Unspecified | commit `06bd5157fbe72c4aba5a3ed7602d5647d08889e5` |
| `gay` | 0.6.9 | git | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | Unspecified | commit `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` |
| `themed-jokers-retriggered` | 0.1.0 | git | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | Unspecified | commit `4215491dffe2ab17f403f32cfedc7fa32617021c` |
| `date-alive` | 1.4.0a | git | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | Unspecified | commit `6dc6e3b95ab0cffa3d18945e92c198f725347473` |
| `one-too-many-api` | 1.0.0 | git | [RakibRyan/after-five-api](https://github.com/RakibRyan/after-five-api) | Unspecified | commit `4280237dd66a4902479781d3724fa6268465c908` |
| `deck-inversion-challenge-config` | 0.0.0 | git | [tgreenmonkey/Deck-Inversion-Challenge-Konfiguration](https://github.com/tgreenmonkey/Deck-Inversion-Challenge-Konfiguration) | Unspecified | commit `84057c518aa02c306da4d29bf39bbb474f1b7607` |
| `jank-jonklers` | 0.21 | git | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | Unspecified | commit `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` |
| `manual-flip` | 1.0.0 | git | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | Unspecified | commit `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` |
| `starrail-events` | 1.1.0 | git | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | Unspecified | commit `7b39b09f7d8fd8028ac544e3821ca344b4036cca` |
| `balatro-safety` | 1.0.0 | git | [Zei33/balatro-safety-balamod](https://github.com/Zei33/balatro-safety-balamod) | Unspecified | commit `33908ec744c32eacf7674daf3857e75989f072a4` |
| `deselect-all` | 1.0.0 | git | [Zei33/deselect-all-balamod](https://github.com/Zei33/deselect-all-balamod) | Unspecified | commit `5c996fca3196ef5962b0571ffdb85f98d9801a31` |
| `amplified-screen-shake` | 1.0.1 | git | [developerrowan/amplifiedscreenshake](https://github.com/developerrowan/amplifiedscreenshake) | Unspecified | commit `06bd5157fbe72c4aba5a3ed7602d5647d08889e5` |
| `gay` | 0.6.9 | git | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | Unspecified | commit `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` |
| `themed-jokers-retriggered` | 0.1.0 | git | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | Unspecified | commit `4215491dffe2ab17f403f32cfedc7fa32617021c` |
| `badlatro` | 0.0.1~ALPHA | git | [CrazyCat911/Badlatro](https://github.com/CrazyCat911/Badlatro) | Unspecified | commit `d46ef89dbebc58c6b68c6b54b2e1659245d94933` |
| `balatroman` | 0 | git | [Gahxzafe/I-wanna-be-the-balatroman](https://github.com/Gahxzafe/I-wanna-be-the-balatroman) | Unspecified | commit `6befea90e3c6620007dfae58eeca0de9dfba2930` |
| `left-tags` | 1.2.1 | git | [andy-balatro/Left-Tags](https://github.com/andy-balatro/Left-Tags) | Unspecified | commit `2a596f7e9d5e603d9aa44fb18679eaa463f51692` |
| `plus-joker` | 1.0.0 | git | [msf1zz/plusjoker](https://github.com/msf1zz/plusjoker) | Unspecified | commit `564f4d4f1005e7821628e0974261a3333ad4a866` |
| `lynverse-jokers` | 2.0.0 | git | [AlexyoTheFirst/Lynverse-Jokers](https://github.com/AlexyoTheFirst/Lynverse-Jokers) | Unspecified | commit `7fb73bca58f5fbbf5a8e97a813aa28f42e288305` |
| `math-blinds` | 1.0.0 | git | [Bazinga9000/MathBlinds](https://github.com/Bazinga9000/MathBlinds) | Unspecified | commit `8807e864055b5f1c2f8e5c99c3b0dbde68d7bef8` |
| `survival` | 1.0.0 | git | [Aurelius7309/Survival](https://github.com/Aurelius7309/Survival) | Unspecified | commit `cb3b78cb347111b148646c81f82d72b0a13a45c7` |
| `d6-jokers` | 0.7.22 | git | [GauntletGames-2086/D6-Jokers](https://github.com/GauntletGames-2086/D6-Jokers) | Unspecified | commit `ac2a2ae675aa81525fefefb7d07136b307f7aa9b` |
| `distro` | 1.0.0 | git | [dvrp0/distro](https://github.com/dvrp0/distro) | Unspecified | commit `ecfb89c04be88f43633b88f3ee9f24c50bc7e510` |
| `spectral-recolours` | 1.0.0 | git | [Eremel/SpectralRecolours](https://github.com/Eremel/SpectralRecolours) | Unspecified | commit `e3f6a4d1e008118d32fc570b9796f7c4018a1557` |
| `deluxe-consumables` | 2.0.0 | git | [JeffVi/DX-Tarots](https://github.com/JeffVi/DX-Tarots) | Unspecified | commit `b234ecc8ea4ce1e166940288cefcaeb2b516e350` |
| `balaquints` | 1.1 | git | [Luuumine/BalaQuints](https://github.com/Luuumine/BalaQuints) | Unspecified | commit `cf284d9f0622a59b5e442a8e2621b8e032cd580c` |
| `card-back-injection` | 2.1.1 | git | [Ken-Shi/Balatro_CardBackInjection](https://github.com/Ken-Shi/Balatro_CardBackInjection) | Unspecified | commit `96eea64a8734f243e9004bb138d4f501e487b769` |
| `neow-blessings` | 1.0.0 | git | [kjossul/NeowBlessings](https://github.com/kjossul/NeowBlessings) | Unspecified | commit `51da84d65c42bc63631a12683374e3dd02d7ad9d` |
| `redux-arcanum` | 2.0.3 | git | [jumbocarrot0/Redux-Arcanum](https://github.com/jumbocarrot0/Redux-Arcanum) | Unspecified | commit `45bfdf552d615f4c6ef604111498d322a5a83fbd` |
| `harambes-chosen` | 1.0.1 | git | [JulianDeclercq/harambes-chosen](https://github.com/JulianDeclercq/harambes-chosen) | Unspecified | commit `46443f892f49e53e70cf304d4f1fdb222ccfb6df` |
| `mikas-mod-collection` | 0.13.3 | git | [MikaSchoenmakers/MikasBalatro](https://github.com/MikaSchoenmakers/MikasBalatro) | Unspecified | commit `496ed36cd8c14e31dcee0279b29afc2dd3a7f7fc` |
| `mor-jokers` | 4.0.0 | git | [morpline/morjokers](https://github.com/morpline/morjokers) | Unspecified | commit `1d6514a1c8dd617d18d5d6ee0bb8c6615072d826` |
| `house-of-hearts` | 1.8.2 | git | [plagger7/house-of-hearts](https://github.com/plagger7/house-of-hearts) | Unspecified | commit `791e3c308d982e2340ce5b6e376ae56dd3cf37c1` |
| `date-alive` | 1.4.0a | git | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | Unspecified | commit `6dc6e3b95ab0cffa3d18945e92c198f725347473` |
| `one-too-many-api` | 1.0.0 | git | [RakibRyan/after-five-api](https://github.com/RakibRyan/after-five-api) | Unspecified | commit `4280237dd66a4902479781d3724fa6268465c908` |
| `deck-inversion-challenge-config` | 0.0.0 | git | [tgreenmonkey/Deck-Inversion-Challenge-Konfiguration](https://github.com/tgreenmonkey/Deck-Inversion-Challenge-Konfiguration) | Unspecified | commit `84057c518aa02c306da4d29bf39bbb474f1b7607` |
| `jank-jonklers` | 0.21 | git | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | Unspecified | commit `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` |
| `manual-flip` | 1.0.0 | git | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | Unspecified | commit `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` |
| `starrail-events` | 1.1.0 | git | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | Unspecified | commit `7b39b09f7d8fd8028ac544e3821ca344b4036cca` |
| `balatro-safety` | 1.0.0 | git | [Zei33/balatro-safety-balamod](https://github.com/Zei33/balatro-safety-balamod) | Unspecified | commit `33908ec744c32eacf7674daf3857e75989f072a4` |
| `deselect-all` | 1.0.0 | git | [Zei33/deselect-all-balamod](https://github.com/Zei33/deselect-all-balamod) | Unspecified | commit `5c996fca3196ef5962b0571ffdb85f98d9801a31` |
| `amplified-screen-shake` | 1.0.1 | git | [developerrowan/amplifiedscreenshake](https://github.com/developerrowan/amplifiedscreenshake) | Unspecified | commit `06bd5157fbe72c4aba5a3ed7602d5647d08889e5` |
| `gay` | 0.6.9 | git | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | Unspecified | commit `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` |
| `themed-jokers-retriggered` | 0.1.0 | git | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | Unspecified | commit `4215491dffe2ab17f403f32cfedc7fa32617021c` |
| `date-alive` | 1.4.0a | git | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | Unspecified | commit `6dc6e3b95ab0cffa3d18945e92c198f725347473` |
| `one-too-many-api` | 1.0.0 | git | [RakibRyan/after-five-api](https://github.com/RakibRyan/after-five-api) | Unspecified | commit `4280237dd66a4902479781d3724fa6268465c908` |
| `deck-inversion-challenge-config` | 0.0.0 | git | [tgreenmonkey/Deck-Inversion-Challenge-Konfiguration](https://github.com/tgreenmonkey/Deck-Inversion-Challenge-Konfiguration) | Unspecified | commit `84057c518aa02c306da4d29bf39bbb474f1b7607` |
| `jank-jonklers` | 0.21 | git | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | Unspecified | commit `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` |
| `manual-flip` | 1.0.0 | git | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | Unspecified | commit `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` |
| `starrail-events` | 1.1.0 | git | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | Unspecified | commit `7b39b09f7d8fd8028ac544e3821ca344b4036cca` |
| `balatro-safety` | 1.0.0 | git | [Zei33/balatro-safety-balamod](https://github.com/Zei33/balatro-safety-balamod) | Unspecified | commit `33908ec744c32eacf7674daf3857e75989f072a4` |
| `deselect-all` | 1.0.0 | git | [Zei33/deselect-all-balamod](https://github.com/Zei33/deselect-all-balamod) | Unspecified | commit `5c996fca3196ef5962b0571ffdb85f98d9801a31` |
| `amplified-screen-shake` | 1.0.1 | git | [developerrowan/amplifiedscreenshake](https://github.com/developerrowan/amplifiedscreenshake) | Unspecified | commit `06bd5157fbe72c4aba5a3ed7602d5647d08889e5` |
| `gay` | 0.6.9 | git | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | Unspecified | commit `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` |
| `themed-jokers-retriggered` | 0.1.0 | git | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | Unspecified | commit `4215491dffe2ab17f403f32cfedc7fa32617021c` |
| `d6-jokers` | 0.7.22 | git | [GauntletGames-2086/D6-Jokers](https://github.com/GauntletGames-2086/D6-Jokers) | Unspecified | commit `ac2a2ae675aa81525fefefb7d07136b307f7aa9b` |
| `distro` | 1.0.0 | git | [dvrp0/distro](https://github.com/dvrp0/distro) | Unspecified | commit `ecfb89c04be88f43633b88f3ee9f24c50bc7e510` |
| `spectral-recolours` | 1.0.0 | git | [Eremel/SpectralRecolours](https://github.com/Eremel/SpectralRecolours) | Unspecified | commit `e3f6a4d1e008118d32fc570b9796f7c4018a1557` |
| `deluxe-consumables` | 2.0.0 | git | [JeffVi/DX-Tarots](https://github.com/JeffVi/DX-Tarots) | Unspecified | commit `b234ecc8ea4ce1e166940288cefcaeb2b516e350` |
| `balaquints` | 1.1 | git | [Luuumine/BalaQuints](https://github.com/Luuumine/BalaQuints) | Unspecified | commit `cf284d9f0622a59b5e442a8e2621b8e032cd580c` |
| `card-back-injection` | 2.1.1 | git | [Ken-Shi/Balatro_CardBackInjection](https://github.com/Ken-Shi/Balatro_CardBackInjection) | Unspecified | commit `96eea64a8734f243e9004bb138d4f501e487b769` |
| `neow-blessings` | 1.0.0 | git | [kjossul/NeowBlessings](https://github.com/kjossul/NeowBlessings) | Unspecified | commit `51da84d65c42bc63631a12683374e3dd02d7ad9d` |
| `redux-arcanum` | 2.0.3 | git | [jumbocarrot0/Redux-Arcanum](https://github.com/jumbocarrot0/Redux-Arcanum) | Unspecified | commit `45bfdf552d615f4c6ef604111498d322a5a83fbd` |
| `harambes-chosen` | 1.0.1 | git | [JulianDeclercq/harambes-chosen](https://github.com/JulianDeclercq/harambes-chosen) | Unspecified | commit `46443f892f49e53e70cf304d4f1fdb222ccfb6df` |
| `mikas-mod-collection` | 0.13.3 | git | [MikaSchoenmakers/MikasBalatro](https://github.com/MikaSchoenmakers/MikasBalatro) | Unspecified | commit `496ed36cd8c14e31dcee0279b29afc2dd3a7f7fc` |
| `mor-jokers` | 4.0.0 | git | [morpline/morjokers](https://github.com/morpline/morjokers) | Unspecified | commit `1d6514a1c8dd617d18d5d6ee0bb8c6615072d826` |
| `house-of-hearts` | 1.8.2 | git | [plagger7/house-of-hearts](https://github.com/plagger7/house-of-hearts) | Unspecified | commit `791e3c308d982e2340ce5b6e376ae56dd3cf37c1` |
| `date-alive` | 1.4.0a | git | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | Unspecified | commit `6dc6e3b95ab0cffa3d18945e92c198f725347473` |
| `one-too-many-api` | 1.0.0 | git | [RakibRyan/after-five-api](https://github.com/RakibRyan/after-five-api) | Unspecified | commit `4280237dd66a4902479781d3724fa6268465c908` |
| `deck-inversion-challenge-config` | 0.0.0 | git | [tgreenmonkey/Deck-Inversion-Challenge-Konfiguration](https://github.com/tgreenmonkey/Deck-Inversion-Challenge-Konfiguration) | Unspecified | commit `84057c518aa02c306da4d29bf39bbb474f1b7607` |
| `jank-jonklers` | 0.21 | git | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | Unspecified | commit `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` |
| `manual-flip` | 1.0.0 | git | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | Unspecified | commit `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` |
| `starrail-events` | 1.1.0 | git | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | Unspecified | commit `7b39b09f7d8fd8028ac544e3821ca344b4036cca` |
| `balatro-safety` | 1.0.0 | git | [Zei33/balatro-safety-balamod](https://github.com/Zei33/balatro-safety-balamod) | Unspecified | commit `33908ec744c32eacf7674daf3857e75989f072a4` |
| `deselect-all` | 1.0.0 | git | [Zei33/deselect-all-balamod](https://github.com/Zei33/deselect-all-balamod) | Unspecified | commit `5c996fca3196ef5962b0571ffdb85f98d9801a31` |
| `amplified-screen-shake` | 1.0.1 | git | [developerrowan/amplifiedscreenshake](https://github.com/developerrowan/amplifiedscreenshake) | Unspecified | commit `06bd5157fbe72c4aba5a3ed7602d5647d08889e5` |
| `gay` | 0.6.9 | git | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | Unspecified | commit `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` |
| `themed-jokers-retriggered` | 0.1.0 | git | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | Unspecified | commit `4215491dffe2ab17f403f32cfedc7fa32617021c` |
| `date-alive` | 1.4.0a | git | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | Unspecified | commit `6dc6e3b95ab0cffa3d18945e92c198f725347473` |
| `one-too-many-api` | 1.0.0 | git | [RakibRyan/after-five-api](https://github.com/RakibRyan/after-five-api) | Unspecified | commit `4280237dd66a4902479781d3724fa6268465c908` |
| `deck-inversion-challenge-config` | 0.0.0 | git | [tgreenmonkey/Deck-Inversion-Challenge-Konfiguration](https://github.com/tgreenmonkey/Deck-Inversion-Challenge-Konfiguration) | Unspecified | commit `84057c518aa02c306da4d29bf39bbb474f1b7607` |
| `jank-jonklers` | 0.21 | git | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | Unspecified | commit `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` |
| `manual-flip` | 1.0.0 | git | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | Unspecified | commit `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` |
| `starrail-events` | 1.1.0 | git | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | Unspecified | commit `7b39b09f7d8fd8028ac544e3821ca344b4036cca` |
| `balatro-safety` | 1.0.0 | git | [Zei33/balatro-safety-balamod](https://github.com/Zei33/balatro-safety-balamod) | Unspecified | commit `33908ec744c32eacf7674daf3857e75989f072a4` |
| `deselect-all` | 1.0.0 | git | [Zei33/deselect-all-balamod](https://github.com/Zei33/deselect-all-balamod) | Unspecified | commit `5c996fca3196ef5962b0571ffdb85f98d9801a31` |
| `amplified-screen-shake` | 1.0.1 | git | [developerrowan/amplifiedscreenshake](https://github.com/developerrowan/amplifiedscreenshake) | Unspecified | commit `06bd5157fbe72c4aba5a3ed7602d5647d08889e5` |
| `gay` | 0.6.9 | git | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | Unspecified | commit `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` |
| `themed-jokers-retriggered` | 0.1.0 | git | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | Unspecified | commit `4215491dffe2ab17f403f32cfedc7fa32617021c` |

The `lovely` SHA-256 matches the GitHub release asset digest and a fresh
download of the Windows ZIP. Lovely is a native injector: it installs
`winmm.dll` beside `Balatro.exe`, so its manifest sets `native_injector` and
Modn requires explicit approval before installing it.

Steamodded has no redistributed archive. Modn fetches the pinned commit from
`Steamodded/smods` and installs the tree under the Balatro content root
(`%APPDATA%/Balatro/Mods/smods/`). Its manifest declares `lovely` as a
dependency, because Steamodded loads through the Lovely injector.

On 2026-12-04, 68 community Balatro mods sourced from
[jie65535/awesome-balatro](https://github.com/jie65535/awesome-balatro) and
GitHub topic `balatro-mod` were added as pinned `git` sources. Each repository
was inspected at its pinned commit to confirm regular-file-only trees (no
symbolic links or submodules), no executable payloads, and a root `lovely.toml`
or mod manifest JSON. `games/balatro/module.lua` was updated to `0.4.0` to
classify flat-root mod repositories and to narrow `is_save_or_settings` to
Balatro save slots (`1/`, `2/`, `3/`) and `.jkr` files rather than blocking mod
assets or configs named `settings.*`.

## Rehash to contract v2

`rehash_main.py` converted 33 packages to bucket contract v2 on 2026-11-24 (UTC).
Each archive was verified against its old SHA-256 pin before `modn catalog hash`
printed its BLAKE3 pin. Git-only records keep their commit pin and have no archive digest.

| Package | Old SHA-256 | New BLAKE3 |
| --- | --- | --- |
| `balatro/lovely` | `7f481f984ab8ee633c90ce18220c88a2da8f93ca86b6c3e3ff70a725c05807ab` | `c811206f1421ece0ce272edd243364b908bfbd3f1062355b5c5cc35af7f2a4ac` |
| `balatro/steamodded` | git source | git commit pin |
| `cyberpunk-2077/all-vanilla-clothes-atelier-store` | `041b2358935e2520427343046074abf19f59dcad7d9d789d93d3f81b683fb423` | `9fb844b3508923101055d8b09f43ed4d715b6c02c74246afb8e9392beaee4399` |
| `cyberpunk-2077/archivexl` | `25d0493a1b3e8ec4c26b7144a4d8f1a1def4d6dc840fff94b4c91c908583da09` | `cbf137f3123ff10eaf008e9953ebb67f2dc6bcd500a7073d837f29a5ed0176f4` |
| `cyberpunk-2077/autoloot` | `0ed67b61ad2afc6a124445b5d2394f2d81daea91a8e5750e97f31a319bf6e1a9` | `72cd57d8358a5cc4f88bfa6dc383ab8c8799673a84439c70302a8b465fcc7d13` |
| `cyberpunk-2077/better-loot-markers` | `e0f77b22e12f913929b31baa0e442833ae9c9a196718d3bb5bf4a9cd15cb3d49` | `12ead61dcd18d058da81f48c28c45fdf1554b545b092ebd6d676ed6bde007fe0` |
| `cyberpunk-2077/browser-extension` | `c290f0db802a00233e8f70f218248abdc6acdbe3348eceb484f33e2e1a75087d` | `f4de69ff8d26db98e4e850f9e4df87162d279a684b17459e2aa83d9f3f82cecc` |
| `cyberpunk-2077/cet` | `2e52be4ed431fad787e64ecbf75db346b4224577d2b89894912bc3f159020e73` | `8b81ebcd75af7c8322cb2fa06ddd3e00bc77cd3eb84b0cd7fcb1e36563d86dd7` |
| `cyberpunk-2077/clean-voiceovers` | `a3ed0abda2a921acb341b6d7e08b3df70bf90407d49f2be2139a65ece567c15d` | `9cd0c1595a1f3886a5ce00b172e3bbb991a77d679fd85b54365835973961136f` |
| `cyberpunk-2077/codeware` | `269b65b8b97d26ea85d4516f5eb34c01a19dc85e299be57fb4f764e16c164dd2` | `28785048cf3152bc73aff7b2ad4a37f20cbf8a46a75c0d33b6fb563da882afdd` |
| `cyberpunk-2077/custom-quickslots` | `988a229108495aed4052582363f006521e809bb03e1486bd02eed0dccb8c0c1c` | `056fbe325f25a04e15f5094ef2037c83bbb8afd066cec0411f336a3b6dad7798` |
| `cyberpunk-2077/cyberarms-patch` | `600438d4b7ae20b865e55c7d2bf3362aec62285c79cbcb7694f3d24e1a61b8b8` | `4a053800992065d2acf75aee4446f896c995278cdf01ad06366e909f4ede0e42` |
| `cyberpunk-2077/disclosed-hidden-gems` | `a5edd0200eab1560fdebd2608e488819e689b6fc1e2913f67b85b479abf9c5ba` | `8b351d88d9e80951167e6fcf8eae2f1b81bf2d74cdb8b9827c11344d71919a56` |
| `cyberpunk-2077/drone-companions` | `6c6454fe0c63e0cbd9fc363674bce1a6bf003d3cd73327e8f5f25355f5ded83e` | `0b1e828ac282f02dcd0a992c0ec4ffcc8ca3fc81cf790fd4581a73109cdd20c4` |
| `cyberpunk-2077/equipment-ex` | `bd3628af0851af4cc5083e40f890e9e7423305cb7e3017f48f9e06a8bc6b6e17` | `5dbc56dd57e9295f21b27a32a0b6c5df4396b07e1492558c24be08e926f0237d` |
| `cyberpunk-2077/hd-reworked-project` | `3569925c14b5ae9dad937673b0af995f7e63e8d2ad3b999aa0b8f7c740998e08` | `c8c93e668061279461de9e23561f98fd8d76b2444655d8913ec390cce1c75d55` |
| `cyberpunk-2077/hide-read-shards` | `d3a31e5a6837af4b0df31c57e2b6951455c6918c464371cf9e4a673854622a88` | `9611e038552d855ea9102bd375fb53006cce132cfb155cc9c2984414ef479c43` |
| `cyberpunk-2077/input-loader` | `6b420ba1e27b2e13c275a576a37a17d48771a0d35e52731f08e3584444a3e2b9` | `16213be32efbb5794ed37bb4ea7b316c778562bfdad31d119fb85569b7792fff` |
| `cyberpunk-2077/limited-hud` | `8920cbfce0b7c57c0f879f7925aafa2ab920c8d92cdcd8c405757f2bdf890c7a` | `89034978d2cd8fc2a5f2494a7f944a0c30dd218e3356ebcbb3365e0f5776ec0b` |
| `cyberpunk-2077/mod-settings` | `b9488daa7da85c0430853df4570dbf94dd768d11c4dabee97d732072746d40e7` | `77a58eb48fdcddec17fe51d27fbcdaae3d10ed3c9c321dbcbbeca28c815bf3c4` |
| `cyberpunk-2077/native-settings-ui-side-menu-add-on` | `8f50d4db5c5718c02a19eed27a1c5bfdf21f72f556e353aaa783ce5c6ef05bf6` | `048c5a46adb802985a6fb2001f8546e821fccec4deaaf5bd26a93c5d86a21060` |
| `cyberpunk-2077/native-settings-ui` | `8f9c6f5b0ef193f088376e738634449179b9f333c26610fbbcd0b17a14dbfb90` | `1333ecb656a783ac8c45de8449b9a48beeda705e3cc644d49199b4d6bd203b45` |
| `cyberpunk-2077/no-intro-videos` | `6d5d0ef603466da3544867b84f946d2f0cd9c3bcd2ad3490fb60e2d601388aef` | `ed855eb9a039126864bab04cc6b8b117259aab9b870add7e0e2788ac8973bfc3` |
| `cyberpunk-2077/ping` | `8c30560583f7d8e63dc2466ee3d287ed9394c4ecaec25187cd01b8e437027544` | `decb03f155225e737a34c4af2e4988fafb82df043afa727cb7a7a475c24d2d21` |
| `cyberpunk-2077/preem-scanner` | `2c09a98af40853dbf70206b584967d922aee72674edc2ce5f430ce6eede0a1e0` | `d487379d091c77ee9364cd6adaf641c47e662c62092aa7dcb030d097e48a5ece` |
| `cyberpunk-2077/preem-scopes` | `b7a45788f7effc66d8a6b2ac7a7d701621ef40ba60b28c10aab01e2f57a04ed3` | `7b4c29b1cbff8ecf11199de7aca7b5ef133a4882169eedff91a1c20b5c571dcb` |
| `cyberpunk-2077/red4ext` | `b9ae4351f547f90af58dfbf7445d45c55cd5ba24fbee27fb16fb5d91e9df621e` | `0702ab607c8269acdd3ad7113bddf950118714824a08459b3e5d9a766bcfb9c4` |
| `cyberpunk-2077/redscript` | `882c57a80b07e453bc8a34cd8430f460aceed789581de8743638e19dcfb7936f` | `dc1e6b17595832d5c95b72ac3f3ef596688827a93588c58fe474db5617ad608e` |
| `cyberpunk-2077/tweakxl` | `a7c39b769e6c51d9f27412a101fb87e6a1fb8452f0e37ee0d1d1f3f44e656fa8` | `f716680cfd41458f43a808697d2b96e3f1f0a6881992b5fcc95d0fe6894bbf45` |
| `cyberpunk-2077/virtual-atelier-delivery` | `65d87b33af91c5704cea00c656bec7a7bd3148d7cb8a9a466fe54190e008b457` | `9234e3f0b39556e1fda92dd01034ffe16e87bebb606012fdd107e3d86f971e91` |
| `cyberpunk-2077/virtual-atelier` | `c0f27177a5f4d40f97923b775d8ab14d553f1d412940ac5bff9a9479717a6f7f` | `c53f97ce2c6a038c7f097aa5a3ecc80e8196efc005705dc1332ed3c2da94a27d` |
| `cyberpunk-2077/virtual-car-dealer` | `a161a4b0af082bf4cb83ae0badf35136ef37134330e949e1dfb587abcfaa913b` | `6d23bc66054011eeebaebd6dc6633533addb26f612ed737ad155821260837c0c` |
| `cyberpunk-2077/weather-probability-rebalance` | `e565255db10053bf1feb0c4b6373bce7a631b14191401278475d7f186d6ee10a` | `d307d51f8ef3192fb1a3bb70f6aefe27445d698e049132c7fe19ee7e47b71894` |
