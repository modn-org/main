# Official `main` bucket provenance

Evidence for each package in the official bucket. The Cyberpunk 2077 entries
were inspected 2026-10-31 and 2026-11-07, and the Balatro entries 2026-11-07.
Modn does not mirror or redistribute any of these archives.

On 2026-12-15, the bucket removed its 22 Nexus-hosted Cyberpunk 2077
manifests (issue #15). Modn installs those mods from `nxm://` Mod Manager
Download links instead. The Cyberpunk module declares
`"nexus_domain": "cyberpunk2077"`, so Modn resolves the game from the link.
The removed packages no longer appear in the tables below. Dated notes that
describe them stay as history.

## Sources

- **https**: the original GitHub release asset. When the manifest has
  `upstream_sha256`, that value matches the `digest` GitHub publishes for the
  asset and a fresh download. The update workflow downloads a newer asset, pins
  its BLAKE3 and removes `upstream_sha256`, which described the old asset.
- **nexus**: no package in this bucket uses a Nexus source after 2026-12-15.
  Nexus-hosted mods install through direct `nxm://` links instead. The bucket
  contract still allows other buckets to pin one Nexus Mods file by `mod_id`
  and `file_id`.

| Package | Version | Source | Upstream |
| --- | --- | --- | --- |
| `red4ext` | 1.32.3 | https | [WopsS/RED4ext](https://github.com/WopsS/RED4ext) |
| `redscript` | 1.0.6 | https | [jac3km4/redscript](https://github.com/jac3km4/redscript) |
| `cet` | 1.40.0 | https | [maximegmd/CyberEngineTweaks](https://github.com/maximegmd/CyberEngineTweaks) |
| `archivexl` | 1.29.6 | https | [psiberx/cp2077-archive-xl](https://github.com/psiberx/cp2077-archive-xl) |
| `tweakxl` | 1.13.2 | https | [psiberx/cp2077-tweak-xl](https://github.com/psiberx/cp2077-tweak-xl) |
| `codeware` | 1.23.1 | https | [psiberx/cp2077-codeware](https://github.com/psiberx/cp2077-codeware) |
| `mod-settings` | 0.2.39 | https | [jackhumbert/mod_settings](https://github.com/jackhumbert/mod_settings) |
| `input-loader` | 0.2.7 | https | [jackhumbert/cyberpunk2077-input-loader](https://github.com/jackhumbert/cyberpunk2077-input-loader) |
| `better-loot-markers` | 1.4.1 | https | [rodikh/BetterLootMarkers-Cyberpunk-mod](https://github.com/rodikh/BetterLootMarkers-Cyberpunk-mod) |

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

## Declared executables

`redscript` declares `engine/tools/scc.exe`, the script compiler shipped in its
original Windows ZIP. No other package installs an executable.

## Dependencies

Dependencies list what the upstream author documents as required, plus
anything the inspected archive needs to load. Optional integrations are left
out.

- `cet`: the v1.38.1 README says to install RED4ext first.
- `archivexl`, `tweakxl`, `codeware`: their READMEs require RED4ext 1.32.0+
  and list redscript 0.5.32+ for compatibility. Each ships `.reds` scripts.
  Their manifests declare both as `dependency_versions`.
- `mod-settings`: its v0.2.39 release requires RED4ext 1.32.0+, ArchiveXL
  1.29.0+ and redscript 0.5.32+, which the manifest declares as
  `dependency_versions`. It ships `ModSettings.archive.xl`, which ArchiveXL
  loads.
- `input-loader`: its README says to install RED4ext first, and its release
  requirements list RED4ext 1.32.0+, which the manifest declares as a
  `dependency_version`.
- `better-loot-markers`: its README requires Cyber Engine Tweaks 1.34.1+, which
  its manifest declares as a `dependency_version`.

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
| `lovely` | 0.10.0 | https | [ethangreen-dev/lovely-injector](https://github.com/ethangreen-dev/lovely-injector) | MIT | tag `v0.10.0`, asset `lovely-x86_64-pc-windows-msvc.zip`, SHA-256 `7f481f984ab8ee633c90ce18220c88a2da8f93ca86b6c3e3ff70a725c05807ab` |
| `steamodded` | 26.1223.0 | git | [Steamodded/smods](https://github.com/Steamodded/smods) | GPL-3.0 | commit `980e5264ca22200bc219856d082e51656c1230be` |
| `balatro-draft` | 1.0.0dev | git | [thaeta-of-diamonds/Balatro-Draft](https://github.com/thaeta-of-diamonds/Balatro-Draft) | No upstream license declared | commit `7ae347d055380132ae42a926d6bd8ef0a4abb364` |
| `balatro-multiplayer-api` | 1.0.9 | git | [Balatro-Multiplayer/BalatroMultiplayerAPI](https://github.com/Balatro-Multiplayer/BalatroMultiplayerAPI) | GPL-3.0 | commit `172229f8d8903a1218a1cd2ed52cfbce3d6b5bee` |
| `balatro-multiplayer-pvp` | 1.0.9 | git | [Balatro-Multiplayer/BalatroMultiplayerPvP](https://github.com/Balatro-Multiplayer/BalatroMultiplayerPvP) | GPL-3.0 | commit `fb743dd2a011ae0369c3688e65dbf98b5fac3d40` |
| `balatro-plus` | 1.0.2-a | git | [SomeCoder99/balatro-plus](https://github.com/SomeCoder99/balatro-plus) | No upstream license declared | commit `6ebf7156012481242adc0d9e12537dcf387173f1` |
| `blueprint` | 3.3.3 | git | [stupxd/Blueprint](https://github.com/stupxd/Blueprint) | GPL-3.0 | commit `0d900d8bde09f8685f1e0df823a243bf122f8ea8` |
| `brainstorm` | 1.1.0-alpha | git | [OceanRamen/Brainstorm](https://github.com/OceanRamen/Brainstorm) | MPL-2.0 | commit `9a8fd6a0b9db081087c3359f7fdb9326e58503f9` |
| `card-sleeves` | 1.9.4 | git | [larswijn/CardSleeves](https://github.com/larswijn/CardSleeves) | GPL-3.0 | commit `f655dfc5687c84592dcd558b49e2bd06a61a74eb` |
| `cartomancer` | 4.17.9 | git | [stupxd/Cartomancer](https://github.com/stupxd/Cartomancer) | GPL-3.0 | commit `f328d4684c9e404062cff840b7a8b5e815a61e1f` |
| `debug-plus` | 1.6.0~dev | git | [WilsontheWolf/DebugPlus](https://github.com/WilsontheWolf/DebugPlus) | MPL-2.0 | commit `77e494b68126ef77a2f3c6cea8f025fc577004f9` |
| `dismiss-alert` | 1.0.0 | git | [Breezebuilder/DismissAlert](https://github.com/Breezebuilder/DismissAlert) | GPL-3.0 | commit `391f0d848d8d2ae8739c55d239fa0125b222338b` |
| `fantoms-preview` | 2.5.0 | git | [Fantom-Balatro/Fantoms-Preview](https://github.com/Fantom-Balatro/Fantoms-Preview) | No upstream license declared | commit `ade1c0d89b80133ca8c569e948fb86c149296c4c` |
| `flush-hotkeys` | 1.0.7 | git | [Agoraaa/FlushHotkeys](https://github.com/Agoraaa/FlushHotkeys) | MIT | commit `2f0a91f31a68934fa4784d4718aa4a5afc583c83` |
| `handy` | 2.0.9 | git | [SleepyG11/HandyBalatro](https://github.com/SleepyG11/HandyBalatro) | GPL-3.0 | commit `e8852da2ed3b6dd592c5d788cc851722a95003a9` |
| `joker-display` | 2.0.9 | git | [nh6574/JokerDisplay](https://github.com/nh6574/JokerDisplay) | GPL-3.0 | commit `6fc0fcaa4768ad2b1fb8c3acfed6268182a06e8c` |
| `joker-evolution` | 1.2.3d | git | [SDM0/Joker-Evolution](https://github.com/SDM0/Joker-Evolution) | No upstream license declared | commit `0522c57ad6db4de383e1bfc838c5fad0a2acd46b` |
| `malverk` | 1.1.5 | git | [Eremel/Malverk](https://github.com/Eremel/Malverk) | GPL-3.0 | commit `6eebce050a591e80bc4962f30d200a718ac68943` |
| `more-fluff` | 1.9.99999 | git | [notmario/MoreFluff](https://github.com/notmario/MoreFluff) | No upstream license declared | commit `7743a258c2e9397f11ee54e09499e7d749b1f79f` |
| `saturn` | 0.2.2-E-ALPHA | git | [OceanRamen/Saturn](https://github.com/OceanRamen/Saturn) | GPL-3.0 | commit `f74be8305d871af5ecd3467ab6c88591732d8919` |
| `sculio` | 1.8.1 | git | [crmykybord/Sculio](https://github.com/crmykybord/Sculio) | No upstream license declared | commit `9547f8d743d0285414792ecde3b2646ce95a127c` |
| `sdm0s-stuff` | 1.7.3a | git | [SDM0/SDM_0-s-Stuff](https://github.com/SDM0/SDM_0-s-Stuff) | No upstream license declared | commit `3a0e52b671c71911bfd8780a21450db0a94f9b72` |
| `six-suits` | 1.2.1 | git | [Aurelius7309/SixSuits](https://github.com/Aurelius7309/SixSuits) | GPL-3.0 | commit `d2044ee3590d7598cc9e4df6739aa8e3ee4b1258` |
| `stickers-always-shown` | 1.4.0 | git | [SirMaiquis/Balatro-Stickers-Always-Shown](https://github.com/SirMaiquis/Balatro-Stickers-Always-Shown) | MIT | commit `8bc6d74796aee5e78e817591ea42575099519964` |
| `sticky-fingers` | 1.4.1 | git | [eramdam/sticky-fingers](https://github.com/eramdam/sticky-fingers) | No upstream license declared | commit `4a73d330ccf6c1684d63292148db2745eaf368a6` |
| `system-clock` | 1.7.1 | git | [Breezebuilder/SystemClock](https://github.com/Breezebuilder/SystemClock) | GPL-3.0 | commit `be74324220b42f066309dbb9edbbfd45453435d7` |
| `typist` | 2.3.2 | git | [kasimeka/balatro-typist-mod](https://github.com/kasimeka/balatro-typist-mod) | GPL-3.0 | commit `4c7bd0d878ddb10c86aba8870c720ce382296791` |
| `balatro-stats` | 0.3.0 | git | [jagodben/Balatro-Record-Stats-Mod](https://github.com/jagodben/Balatro-Record-Stats-Mod) | No upstream license declared | commit `3823684318cf1774e798c6248e98da88b3530b7c` |
| `cardsharp` | 1.0.1 | git | [ErikDombi/Cardsharp](https://github.com/ErikDombi/Cardsharp) | MIT | commit `7f824f02a9bf34846906de968ac59612d4eb7bec` |
| `dealers-choice` | 1.1.0 | git | [mysteryAftermath/dealers-choice](https://github.com/mysteryAftermath/dealers-choice) | GPL-3.0 | commit `f26ae58aa5968e6c930dbebbaa3fb760b0f6a9fe` |
| `go-to-bed-minty` | 1.1.1 | git | [wingedcatgirl/Go-To-Bed--Minty](https://github.com/wingedcatgirl/Go-To-Bed--Minty) | No upstream license declared | commit `3899f54f00c67a8ffd4191cd3bb07b1ecacc2ac4` |
| `joker-sell-value` | 1.3.0 | git | [OppositeWolf770/JokerSellValue](https://github.com/OppositeWolf770/JokerSellValue) | No upstream license declared | commit `418806fc7554c20ed29266a991e96e3be483a861` |
| `menthol` | 1.0.1~BETA-20260802 | git | [wingedcatgirl/Menthol](https://github.com/wingedcatgirl/Menthol) | NOASSERTION | commit `84df1e43cb44eefc8c57c0efae120e2580e6d487` |
| `milatro` | 1.1.0 | git | [milankapitein/milatro-mod](https://github.com/milankapitein/milatro-mod) | No upstream license declared | commit `388996717a45404d0078eaa8ff6345d220dd5d20` |
| `opandoras-box` | 1.0.0 | git | [ohpahn/opandoras-box](https://github.com/ohpahn/opandoras-box) | No upstream license declared | commit `290101d2b62d7d24b0cb85abb9ac411bb88ec66f` |
| `planet-card-cash-out` | 1.0.0 | git | [antler5/Balatro-Planet-Card-Cash-Out-Mod](https://github.com/antler5/Balatro-Planet-Card-Cash-Out-Mod) | GPL-3.0 | commit `06072e2e36eeaa2a4213c3cbcfbf2f31c5032436` |
| `planet-x` | 0.1.0 | git | [RenSnek/PlanetX](https://github.com/RenSnek/PlanetX) | No upstream license declared | commit `1e513574e1625bbdc96beff4b738c17d600552aa` |
| `re-unlock-all` | 1.1.2 | git | [wingedcatgirl/re-Unlock-All](https://github.com/wingedcatgirl/re-Unlock-All) | NOASSERTION | commit `3d7a193197a16d3a9dd075dd18bd1c53afc0726b` |
| `simple-fps-display` | 1.0.0 | git | [RakibRyan/simple-fps-display-balatro](https://github.com/RakibRyan/simple-fps-display-balatro) | No upstream license declared | commit `245cb8408918bb12fb8c48b032a7c3c5fd38d2ab` |
| `spectrum-framework` | 1.0.0~BETA-20250904 | git | [wingedcatgirl/SpectrumFramework](https://github.com/wingedcatgirl/SpectrumFramework) | NOASSERTION | commit `ad536b5e738daaa555bca899377aef183924924b` |
| `faint-disarray` | 0.0.0-redo | git | [overajhe92e/isos-hellishlandfill](https://github.com/overajhe92e/isos-hellishlandfill) | No upstream license declared | commit `88d78841096b6c3517777ef4df28e2cf8aedbb48` |
| `foresight` | 1.0.0 | git | [ErikDombi/Foresight](https://github.com/ErikDombi/Foresight) | Unspecified | commit `31dabff7deb939c79db92eb054006da01d5d5507` |
| `re-blue-stake` | 0.2.1 | git | [wingedcatgirl/re-Blue-Stake](https://github.com/wingedcatgirl/re-Blue-Stake) | No upstream license declared | commit `96b52f714219c6a90298b59ac00b2631ac6be7a4` |
| `shop-curator` | 1.2.0 | git | [BaconRollz14/balatro-shop-curator](https://github.com/BaconRollz14/balatro-shop-curator) | No upstream license declared | commit `7a0ce3df12538ad46ab68cd7cb9945ac0282e4df` |
| `badlatro` | 0.0.1~ALPHA | git | [CrazyCat911/Badlatro](https://github.com/CrazyCat911/Badlatro) | No upstream license declared | commit `d46ef89dbebc58c6b68c6b54b2e1659245d94933` |
| `balatroman` | 0 | git | [Gahxzafe/I-wanna-be-the-balatroman](https://github.com/Gahxzafe/I-wanna-be-the-balatroman) | No upstream license declared | commit `6befea90e3c6620007dfae58eeca0de9dfba2930` |
| `left-tags` | 1.3.0 | git | [andy-balatro/Left-Tags](https://github.com/andy-balatro/Left-Tags) | No upstream license declared | commit `dcd66098d06bc20c1cf0e97cfde75be95dc8dd48` |
| `plus-joker` | 1.0.0 | git | [msf1zz/plusjoker](https://github.com/msf1zz/plusjoker) | No upstream license declared | commit `564f4d4f1005e7821628e0974261a3333ad4a866` |
| `lynverse-jokers` | 2.1.1 | git | [AlexyoTheFirst/Lynverse-Jokers](https://github.com/AlexyoTheFirst/Lynverse-Jokers) | Unspecified | commit `0a6177f8263a02104b6d7059fae8a495757b54dd` |
| `math-blinds` | 1.0.0 | git | [Bazinga9000/MathBlinds](https://github.com/Bazinga9000/MathBlinds) | No upstream license declared | commit `8807e864055b5f1c2f8e5c99c3b0dbde68d7bef8` |
| `survival` | 1.0.0 | git | [Aurelius7309/Survival](https://github.com/Aurelius7309/Survival) | Unspecified | commit `cb3b78cb347111b148646c81f82d72b0a13a45c7` |
| `d6-jokers` | 0.7.22 | git | [GauntletGames-2086/D6-Jokers](https://github.com/GauntletGames-2086/D6-Jokers) | Unspecified | commit `ac2a2ae675aa81525fefefb7d07136b307f7aa9b` |
| `distro` | 1.0.0 | git | [dvrp0/distro](https://github.com/dvrp0/distro) | No upstream license declared | commit `ecfb89c04be88f43633b88f3ee9f24c50bc7e510` |
| `spectral-recolours` | 1.0.0 | git | [Eremel/SpectralRecolours](https://github.com/Eremel/SpectralRecolours) | Unspecified | commit `e3f6a4d1e008118d32fc570b9796f7c4018a1557` |
| `deluxe-consumables` | 2.0.0 | git | [JeffVi/DX-Tarots](https://github.com/JeffVi/DX-Tarots) | Unspecified | commit `b234ecc8ea4ce1e166940288cefcaeb2b516e350` |
| `balaquints` | 1.1 | git | [Luuumine/BalaQuints](https://github.com/Luuumine/BalaQuints) | Unspecified | commit `cf284d9f0622a59b5e442a8e2621b8e032cd580c` |
| `card-back-injection` | 2.1.1 | git | [Ken-Shi/Balatro_CardBackInjection](https://github.com/Ken-Shi/Balatro_CardBackInjection) | No upstream license declared | commit `96eea64a8734f243e9004bb138d4f501e487b769` |
| `neow-blessings` | 1.0.0 | git | [kjossul/NeowBlessings](https://github.com/kjossul/NeowBlessings) | No upstream license declared | commit `51da84d65c42bc63631a12683374e3dd02d7ad9d` |
| `redux-arcanum` | 2.0.3 | git | [jumbocarrot0/Redux-Arcanum](https://github.com/jumbocarrot0/Redux-Arcanum) | Unspecified | commit `45bfdf552d615f4c6ef604111498d322a5a83fbd` |
| `harambes-chosen` | 1.0.1 | git | [JulianDeclercq/harambes-chosen](https://github.com/JulianDeclercq/harambes-chosen) | Unspecified | commit `46443f892f49e53e70cf304d4f1fdb222ccfb6df` |
| `mikas-mod-collection` | 0.13.3 | git | [MikaSchoenmakers/MikasBalatro](https://github.com/MikaSchoenmakers/MikasBalatro) | Unspecified | commit `496ed36cd8c14e31dcee0279b29afc2dd3a7f7fc` |
| `mor-jokers` | 4.0.0 | git | [morpline/morjokers](https://github.com/morpline/morjokers) | No upstream license declared | commit `1d6514a1c8dd617d18d5d6ee0bb8c6615072d826` |
| `house-of-hearts` | 1.8.2 | git | [plagger7/house-of-hearts](https://github.com/plagger7/house-of-hearts) | No upstream license declared | commit `791e3c308d982e2340ce5b6e376ae56dd3cf37c1` |
| `date-alive` | 1.4.0a | git | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | No upstream license declared | commit `6dc6e3b95ab0cffa3d18945e92c198f725347473` |
| `one-too-many-api` | 2.0.0 | git | [RakibRyan/after-five-api](https://github.com/RakibRyan/after-five-api) | Unspecified | commit `72d5eb60263db32d1000bc1711ce2f84255bc284` |
| `deck-inversion-challenge-config` | 0.0.0 | git | [tgreenmonkey/Deck-Inversion-Challenge-Konfiguration](https://github.com/tgreenmonkey/Deck-Inversion-Challenge-Konfiguration) | Unspecified | commit `84057c518aa02c306da4d29bf39bbb474f1b7607` |
| `jank-jonklers` | 0.21 | git | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | No upstream license declared | commit `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` |
| `manual-flip` | 1.0.0 | git | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | No upstream license declared | commit `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` |
| `starrail-events` | 1.1.0 | git | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | No upstream license declared | commit `7b39b09f7d8fd8028ac544e3821ca344b4036cca` |
| `balatro-safety` | 1.0.0 | git | [Zei33/balatro-safety-balamod](https://github.com/Zei33/balatro-safety-balamod) | Unspecified | commit `33908ec744c32eacf7674daf3857e75989f072a4` |
| `deselect-all` | 1.0.0 | git | [Zei33/deselect-all-balamod](https://github.com/Zei33/deselect-all-balamod) | Unspecified | commit `5c996fca3196ef5962b0571ffdb85f98d9801a31` |
| `amplified-screen-shake` | 1.0.1 | git | [developerrowan/amplifiedscreenshake](https://github.com/developerrowan/amplifiedscreenshake) | Unspecified | commit `06bd5157fbe72c4aba5a3ed7602d5647d08889e5` |
| `gay` | 0.6.9 | git | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | No upstream license declared | commit `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` |
| `themed-jokers-retriggered` | 0.1.0 | git | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | No upstream license declared | commit `4215491dffe2ab17f403f32cfedc7fa32617021c` |
| `date-alive` | 1.4.0a | git | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | No upstream license declared | commit `6dc6e3b95ab0cffa3d18945e92c198f725347473` |
| `one-too-many-api` | 2.0.0 | git | [RakibRyan/after-five-api](https://github.com/RakibRyan/after-five-api) | Unspecified | commit `72d5eb60263db32d1000bc1711ce2f84255bc284` |
| `deck-inversion-challenge-config` | 0.0.0 | git | [tgreenmonkey/Deck-Inversion-Challenge-Konfiguration](https://github.com/tgreenmonkey/Deck-Inversion-Challenge-Konfiguration) | Unspecified | commit `84057c518aa02c306da4d29bf39bbb474f1b7607` |
| `jank-jonklers` | 0.21 | git | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | No upstream license declared | commit `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` |
| `manual-flip` | 1.0.0 | git | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | No upstream license declared | commit `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` |
| `starrail-events` | 1.1.0 | git | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | No upstream license declared | commit `7b39b09f7d8fd8028ac544e3821ca344b4036cca` |
| `balatro-safety` | 1.0.0 | git | [Zei33/balatro-safety-balamod](https://github.com/Zei33/balatro-safety-balamod) | Unspecified | commit `33908ec744c32eacf7674daf3857e75989f072a4` |
| `deselect-all` | 1.0.0 | git | [Zei33/deselect-all-balamod](https://github.com/Zei33/deselect-all-balamod) | Unspecified | commit `5c996fca3196ef5962b0571ffdb85f98d9801a31` |
| `amplified-screen-shake` | 1.0.1 | git | [developerrowan/amplifiedscreenshake](https://github.com/developerrowan/amplifiedscreenshake) | Unspecified | commit `06bd5157fbe72c4aba5a3ed7602d5647d08889e5` |
| `gay` | 0.6.9 | git | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | No upstream license declared | commit `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` |
| `themed-jokers-retriggered` | 0.1.0 | git | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | No upstream license declared | commit `4215491dffe2ab17f403f32cfedc7fa32617021c` |
| `d6-jokers` | 0.7.22 | git | [GauntletGames-2086/D6-Jokers](https://github.com/GauntletGames-2086/D6-Jokers) | Unspecified | commit `ac2a2ae675aa81525fefefb7d07136b307f7aa9b` |
| `distro` | 1.0.0 | git | [dvrp0/distro](https://github.com/dvrp0/distro) | No upstream license declared | commit `ecfb89c04be88f43633b88f3ee9f24c50bc7e510` |
| `spectral-recolours` | 1.0.0 | git | [Eremel/SpectralRecolours](https://github.com/Eremel/SpectralRecolours) | Unspecified | commit `e3f6a4d1e008118d32fc570b9796f7c4018a1557` |
| `deluxe-consumables` | 2.0.0 | git | [JeffVi/DX-Tarots](https://github.com/JeffVi/DX-Tarots) | Unspecified | commit `b234ecc8ea4ce1e166940288cefcaeb2b516e350` |
| `balaquints` | 1.1 | git | [Luuumine/BalaQuints](https://github.com/Luuumine/BalaQuints) | Unspecified | commit `cf284d9f0622a59b5e442a8e2621b8e032cd580c` |
| `card-back-injection` | 2.1.1 | git | [Ken-Shi/Balatro_CardBackInjection](https://github.com/Ken-Shi/Balatro_CardBackInjection) | No upstream license declared | commit `96eea64a8734f243e9004bb138d4f501e487b769` |
| `neow-blessings` | 1.0.0 | git | [kjossul/NeowBlessings](https://github.com/kjossul/NeowBlessings) | No upstream license declared | commit `51da84d65c42bc63631a12683374e3dd02d7ad9d` |
| `redux-arcanum` | 2.0.3 | git | [jumbocarrot0/Redux-Arcanum](https://github.com/jumbocarrot0/Redux-Arcanum) | Unspecified | commit `45bfdf552d615f4c6ef604111498d322a5a83fbd` |
| `harambes-chosen` | 1.0.1 | git | [JulianDeclercq/harambes-chosen](https://github.com/JulianDeclercq/harambes-chosen) | Unspecified | commit `46443f892f49e53e70cf304d4f1fdb222ccfb6df` |
| `mikas-mod-collection` | 0.13.3 | git | [MikaSchoenmakers/MikasBalatro](https://github.com/MikaSchoenmakers/MikasBalatro) | Unspecified | commit `496ed36cd8c14e31dcee0279b29afc2dd3a7f7fc` |
| `mor-jokers` | 4.0.0 | git | [morpline/morjokers](https://github.com/morpline/morjokers) | No upstream license declared | commit `1d6514a1c8dd617d18d5d6ee0bb8c6615072d826` |
| `house-of-hearts` | 1.8.2 | git | [plagger7/house-of-hearts](https://github.com/plagger7/house-of-hearts) | No upstream license declared | commit `791e3c308d982e2340ce5b6e376ae56dd3cf37c1` |
| `date-alive` | 1.4.0a | git | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | No upstream license declared | commit `6dc6e3b95ab0cffa3d18945e92c198f725347473` |
| `one-too-many-api` | 2.0.0 | git | [RakibRyan/after-five-api](https://github.com/RakibRyan/after-five-api) | Unspecified | commit `72d5eb60263db32d1000bc1711ce2f84255bc284` |
| `deck-inversion-challenge-config` | 0.0.0 | git | [tgreenmonkey/Deck-Inversion-Challenge-Konfiguration](https://github.com/tgreenmonkey/Deck-Inversion-Challenge-Konfiguration) | Unspecified | commit `84057c518aa02c306da4d29bf39bbb474f1b7607` |
| `jank-jonklers` | 0.21 | git | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | No upstream license declared | commit `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` |
| `manual-flip` | 1.0.0 | git | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | No upstream license declared | commit `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` |
| `starrail-events` | 1.1.0 | git | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | No upstream license declared | commit `7b39b09f7d8fd8028ac544e3821ca344b4036cca` |
| `balatro-safety` | 1.0.0 | git | [Zei33/balatro-safety-balamod](https://github.com/Zei33/balatro-safety-balamod) | Unspecified | commit `33908ec744c32eacf7674daf3857e75989f072a4` |
| `deselect-all` | 1.0.0 | git | [Zei33/deselect-all-balamod](https://github.com/Zei33/deselect-all-balamod) | Unspecified | commit `5c996fca3196ef5962b0571ffdb85f98d9801a31` |
| `amplified-screen-shake` | 1.0.1 | git | [developerrowan/amplifiedscreenshake](https://github.com/developerrowan/amplifiedscreenshake) | Unspecified | commit `06bd5157fbe72c4aba5a3ed7602d5647d08889e5` |
| `gay` | 0.6.9 | git | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | No upstream license declared | commit `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` |
| `themed-jokers-retriggered` | 0.1.0 | git | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | No upstream license declared | commit `4215491dffe2ab17f403f32cfedc7fa32617021c` |
| `date-alive` | 1.4.0a | git | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | No upstream license declared | commit `6dc6e3b95ab0cffa3d18945e92c198f725347473` |
| `one-too-many-api` | 2.0.0 | git | [RakibRyan/after-five-api](https://github.com/RakibRyan/after-five-api) | Unspecified | commit `72d5eb60263db32d1000bc1711ce2f84255bc284` |
| `deck-inversion-challenge-config` | 0.0.0 | git | [tgreenmonkey/Deck-Inversion-Challenge-Konfiguration](https://github.com/tgreenmonkey/Deck-Inversion-Challenge-Konfiguration) | Unspecified | commit `84057c518aa02c306da4d29bf39bbb474f1b7607` |
| `jank-jonklers` | 0.21 | git | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | No upstream license declared | commit `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` |
| `manual-flip` | 1.0.0 | git | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | No upstream license declared | commit `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` |
| `starrail-events` | 1.1.0 | git | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | No upstream license declared | commit `7b39b09f7d8fd8028ac544e3821ca344b4036cca` |
| `balatro-safety` | 1.0.0 | git | [Zei33/balatro-safety-balamod](https://github.com/Zei33/balatro-safety-balamod) | Unspecified | commit `33908ec744c32eacf7674daf3857e75989f072a4` |
| `deselect-all` | 1.0.0 | git | [Zei33/deselect-all-balamod](https://github.com/Zei33/deselect-all-balamod) | Unspecified | commit `5c996fca3196ef5962b0571ffdb85f98d9801a31` |
| `amplified-screen-shake` | 1.0.1 | git | [developerrowan/amplifiedscreenshake](https://github.com/developerrowan/amplifiedscreenshake) | Unspecified | commit `06bd5157fbe72c4aba5a3ed7602d5647d08889e5` |
| `gay` | 0.6.9 | git | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | No upstream license declared | commit `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` |
| `themed-jokers-retriggered` | 0.1.0 | git | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | No upstream license declared | commit `4215491dffe2ab17f403f32cfedc7fa32617021c` |
| `badlatro` | 0.0.1~ALPHA | git | [CrazyCat911/Badlatro](https://github.com/CrazyCat911/Badlatro) | No upstream license declared | commit `d46ef89dbebc58c6b68c6b54b2e1659245d94933` |
| `balatroman` | 0 | git | [Gahxzafe/I-wanna-be-the-balatroman](https://github.com/Gahxzafe/I-wanna-be-the-balatroman) | No upstream license declared | commit `6befea90e3c6620007dfae58eeca0de9dfba2930` |
| `left-tags` | 1.3.0 | git | [andy-balatro/Left-Tags](https://github.com/andy-balatro/Left-Tags) | No upstream license declared | commit `dcd66098d06bc20c1cf0e97cfde75be95dc8dd48` |
| `plus-joker` | 1.0.0 | git | [msf1zz/plusjoker](https://github.com/msf1zz/plusjoker) | No upstream license declared | commit `564f4d4f1005e7821628e0974261a3333ad4a866` |
| `lynverse-jokers` | 2.1.1 | git | [AlexyoTheFirst/Lynverse-Jokers](https://github.com/AlexyoTheFirst/Lynverse-Jokers) | Unspecified | commit `0a6177f8263a02104b6d7059fae8a495757b54dd` |
| `math-blinds` | 1.0.0 | git | [Bazinga9000/MathBlinds](https://github.com/Bazinga9000/MathBlinds) | No upstream license declared | commit `8807e864055b5f1c2f8e5c99c3b0dbde68d7bef8` |
| `survival` | 1.0.0 | git | [Aurelius7309/Survival](https://github.com/Aurelius7309/Survival) | Unspecified | commit `cb3b78cb347111b148646c81f82d72b0a13a45c7` |
| `d6-jokers` | 0.7.22 | git | [GauntletGames-2086/D6-Jokers](https://github.com/GauntletGames-2086/D6-Jokers) | Unspecified | commit `ac2a2ae675aa81525fefefb7d07136b307f7aa9b` |
| `distro` | 1.0.0 | git | [dvrp0/distro](https://github.com/dvrp0/distro) | No upstream license declared | commit `ecfb89c04be88f43633b88f3ee9f24c50bc7e510` |
| `spectral-recolours` | 1.0.0 | git | [Eremel/SpectralRecolours](https://github.com/Eremel/SpectralRecolours) | Unspecified | commit `e3f6a4d1e008118d32fc570b9796f7c4018a1557` |
| `deluxe-consumables` | 2.0.0 | git | [JeffVi/DX-Tarots](https://github.com/JeffVi/DX-Tarots) | Unspecified | commit `b234ecc8ea4ce1e166940288cefcaeb2b516e350` |
| `balaquints` | 1.1 | git | [Luuumine/BalaQuints](https://github.com/Luuumine/BalaQuints) | Unspecified | commit `cf284d9f0622a59b5e442a8e2621b8e032cd580c` |
| `card-back-injection` | 2.1.1 | git | [Ken-Shi/Balatro_CardBackInjection](https://github.com/Ken-Shi/Balatro_CardBackInjection) | No upstream license declared | commit `96eea64a8734f243e9004bb138d4f501e487b769` |
| `neow-blessings` | 1.0.0 | git | [kjossul/NeowBlessings](https://github.com/kjossul/NeowBlessings) | No upstream license declared | commit `51da84d65c42bc63631a12683374e3dd02d7ad9d` |
| `redux-arcanum` | 2.0.3 | git | [jumbocarrot0/Redux-Arcanum](https://github.com/jumbocarrot0/Redux-Arcanum) | Unspecified | commit `45bfdf552d615f4c6ef604111498d322a5a83fbd` |
| `harambes-chosen` | 1.0.1 | git | [JulianDeclercq/harambes-chosen](https://github.com/JulianDeclercq/harambes-chosen) | Unspecified | commit `46443f892f49e53e70cf304d4f1fdb222ccfb6df` |
| `mikas-mod-collection` | 0.13.3 | git | [MikaSchoenmakers/MikasBalatro](https://github.com/MikaSchoenmakers/MikasBalatro) | Unspecified | commit `496ed36cd8c14e31dcee0279b29afc2dd3a7f7fc` |
| `mor-jokers` | 4.0.0 | git | [morpline/morjokers](https://github.com/morpline/morjokers) | No upstream license declared | commit `1d6514a1c8dd617d18d5d6ee0bb8c6615072d826` |
| `house-of-hearts` | 1.8.2 | git | [plagger7/house-of-hearts](https://github.com/plagger7/house-of-hearts) | No upstream license declared | commit `791e3c308d982e2340ce5b6e376ae56dd3cf37c1` |
| `date-alive` | 1.4.0a | git | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | No upstream license declared | commit `6dc6e3b95ab0cffa3d18945e92c198f725347473` |
| `one-too-many-api` | 2.0.0 | git | [RakibRyan/after-five-api](https://github.com/RakibRyan/after-five-api) | Unspecified | commit `72d5eb60263db32d1000bc1711ce2f84255bc284` |
| `deck-inversion-challenge-config` | 0.0.0 | git | [tgreenmonkey/Deck-Inversion-Challenge-Konfiguration](https://github.com/tgreenmonkey/Deck-Inversion-Challenge-Konfiguration) | Unspecified | commit `84057c518aa02c306da4d29bf39bbb474f1b7607` |
| `jank-jonklers` | 0.21 | git | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | No upstream license declared | commit `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` |
| `manual-flip` | 1.0.0 | git | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | No upstream license declared | commit `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` |
| `starrail-events` | 1.1.0 | git | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | No upstream license declared | commit `7b39b09f7d8fd8028ac544e3821ca344b4036cca` |
| `balatro-safety` | 1.0.0 | git | [Zei33/balatro-safety-balamod](https://github.com/Zei33/balatro-safety-balamod) | Unspecified | commit `33908ec744c32eacf7674daf3857e75989f072a4` |
| `deselect-all` | 1.0.0 | git | [Zei33/deselect-all-balamod](https://github.com/Zei33/deselect-all-balamod) | Unspecified | commit `5c996fca3196ef5962b0571ffdb85f98d9801a31` |
| `amplified-screen-shake` | 1.0.1 | git | [developerrowan/amplifiedscreenshake](https://github.com/developerrowan/amplifiedscreenshake) | Unspecified | commit `06bd5157fbe72c4aba5a3ed7602d5647d08889e5` |
| `gay` | 0.6.9 | git | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | No upstream license declared | commit `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` |
| `themed-jokers-retriggered` | 0.1.0 | git | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | No upstream license declared | commit `4215491dffe2ab17f403f32cfedc7fa32617021c` |
| `date-alive` | 1.4.0a | git | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | No upstream license declared | commit `6dc6e3b95ab0cffa3d18945e92c198f725347473` |
| `one-too-many-api` | 2.0.0 | git | [RakibRyan/after-five-api](https://github.com/RakibRyan/after-five-api) | Unspecified | commit `72d5eb60263db32d1000bc1711ce2f84255bc284` |
| `deck-inversion-challenge-config` | 0.0.0 | git | [tgreenmonkey/Deck-Inversion-Challenge-Konfiguration](https://github.com/tgreenmonkey/Deck-Inversion-Challenge-Konfiguration) | Unspecified | commit `84057c518aa02c306da4d29bf39bbb474f1b7607` |
| `jank-jonklers` | 0.21 | git | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | No upstream license declared | commit `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` |
| `manual-flip` | 1.0.0 | git | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | No upstream license declared | commit `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` |
| `starrail-events` | 1.1.0 | git | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | No upstream license declared | commit `7b39b09f7d8fd8028ac544e3821ca344b4036cca` |
| `balatro-safety` | 1.0.0 | git | [Zei33/balatro-safety-balamod](https://github.com/Zei33/balatro-safety-balamod) | Unspecified | commit `33908ec744c32eacf7674daf3857e75989f072a4` |
| `deselect-all` | 1.0.0 | git | [Zei33/deselect-all-balamod](https://github.com/Zei33/deselect-all-balamod) | Unspecified | commit `5c996fca3196ef5962b0571ffdb85f98d9801a31` |
| `amplified-screen-shake` | 1.0.1 | git | [developerrowan/amplifiedscreenshake](https://github.com/developerrowan/amplifiedscreenshake) | Unspecified | commit `06bd5157fbe72c4aba5a3ed7602d5647d08889e5` |
| `gay` | 0.6.9 | git | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | No upstream license declared | commit `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` |
| `themed-jokers-retriggered` | 0.1.0 | git | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | No upstream license declared | commit `4215491dffe2ab17f403f32cfedc7fa32617021c` |
| `d6-jokers` | 0.7.22 | git | [GauntletGames-2086/D6-Jokers](https://github.com/GauntletGames-2086/D6-Jokers) | Unspecified | commit `ac2a2ae675aa81525fefefb7d07136b307f7aa9b` |
| `distro` | 1.0.0 | git | [dvrp0/distro](https://github.com/dvrp0/distro) | No upstream license declared | commit `ecfb89c04be88f43633b88f3ee9f24c50bc7e510` |
| `spectral-recolours` | 1.0.0 | git | [Eremel/SpectralRecolours](https://github.com/Eremel/SpectralRecolours) | Unspecified | commit `e3f6a4d1e008118d32fc570b9796f7c4018a1557` |
| `deluxe-consumables` | 2.0.0 | git | [JeffVi/DX-Tarots](https://github.com/JeffVi/DX-Tarots) | Unspecified | commit `b234ecc8ea4ce1e166940288cefcaeb2b516e350` |
| `balaquints` | 1.1 | git | [Luuumine/BalaQuints](https://github.com/Luuumine/BalaQuints) | Unspecified | commit `cf284d9f0622a59b5e442a8e2621b8e032cd580c` |
| `card-back-injection` | 2.1.1 | git | [Ken-Shi/Balatro_CardBackInjection](https://github.com/Ken-Shi/Balatro_CardBackInjection) | No upstream license declared | commit `96eea64a8734f243e9004bb138d4f501e487b769` |
| `neow-blessings` | 1.0.0 | git | [kjossul/NeowBlessings](https://github.com/kjossul/NeowBlessings) | No upstream license declared | commit `51da84d65c42bc63631a12683374e3dd02d7ad9d` |
| `redux-arcanum` | 2.0.3 | git | [jumbocarrot0/Redux-Arcanum](https://github.com/jumbocarrot0/Redux-Arcanum) | Unspecified | commit `45bfdf552d615f4c6ef604111498d322a5a83fbd` |
| `harambes-chosen` | 1.0.1 | git | [JulianDeclercq/harambes-chosen](https://github.com/JulianDeclercq/harambes-chosen) | Unspecified | commit `46443f892f49e53e70cf304d4f1fdb222ccfb6df` |
| `mikas-mod-collection` | 0.13.3 | git | [MikaSchoenmakers/MikasBalatro](https://github.com/MikaSchoenmakers/MikasBalatro) | Unspecified | commit `496ed36cd8c14e31dcee0279b29afc2dd3a7f7fc` |
| `mor-jokers` | 4.0.0 | git | [morpline/morjokers](https://github.com/morpline/morjokers) | No upstream license declared | commit `1d6514a1c8dd617d18d5d6ee0bb8c6615072d826` |
| `house-of-hearts` | 1.8.2 | git | [plagger7/house-of-hearts](https://github.com/plagger7/house-of-hearts) | No upstream license declared | commit `791e3c308d982e2340ce5b6e376ae56dd3cf37c1` |
| `date-alive` | 1.4.0a | git | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | No upstream license declared | commit `6dc6e3b95ab0cffa3d18945e92c198f725347473` |
| `one-too-many-api` | 2.0.0 | git | [RakibRyan/after-five-api](https://github.com/RakibRyan/after-five-api) | Unspecified | commit `72d5eb60263db32d1000bc1711ce2f84255bc284` |
| `deck-inversion-challenge-config` | 0.0.0 | git | [tgreenmonkey/Deck-Inversion-Challenge-Konfiguration](https://github.com/tgreenmonkey/Deck-Inversion-Challenge-Konfiguration) | Unspecified | commit `84057c518aa02c306da4d29bf39bbb474f1b7607` |
| `jank-jonklers` | 0.21 | git | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | No upstream license declared | commit `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` |
| `manual-flip` | 1.0.0 | git | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | No upstream license declared | commit `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` |
| `starrail-events` | 1.1.0 | git | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | No upstream license declared | commit `7b39b09f7d8fd8028ac544e3821ca344b4036cca` |
| `balatro-safety` | 1.0.0 | git | [Zei33/balatro-safety-balamod](https://github.com/Zei33/balatro-safety-balamod) | Unspecified | commit `33908ec744c32eacf7674daf3857e75989f072a4` |
| `deselect-all` | 1.0.0 | git | [Zei33/deselect-all-balamod](https://github.com/Zei33/deselect-all-balamod) | Unspecified | commit `5c996fca3196ef5962b0571ffdb85f98d9801a31` |
| `amplified-screen-shake` | 1.0.1 | git | [developerrowan/amplifiedscreenshake](https://github.com/developerrowan/amplifiedscreenshake) | Unspecified | commit `06bd5157fbe72c4aba5a3ed7602d5647d08889e5` |
| `gay` | 0.6.9 | git | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | No upstream license declared | commit `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` |
| `themed-jokers-retriggered` | 0.1.0 | git | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | No upstream license declared | commit `4215491dffe2ab17f403f32cfedc7fa32617021c` |
| `date-alive` | 1.4.0a | git | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | No upstream license declared | commit `6dc6e3b95ab0cffa3d18945e92c198f725347473` |
| `one-too-many-api` | 2.0.0 | git | [RakibRyan/after-five-api](https://github.com/RakibRyan/after-five-api) | Unspecified | commit `72d5eb60263db32d1000bc1711ce2f84255bc284` |
| `deck-inversion-challenge-config` | 0.0.0 | git | [tgreenmonkey/Deck-Inversion-Challenge-Konfiguration](https://github.com/tgreenmonkey/Deck-Inversion-Challenge-Konfiguration) | Unspecified | commit `84057c518aa02c306da4d29bf39bbb474f1b7607` |
| `jank-jonklers` | 0.21 | git | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | No upstream license declared | commit `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` |
| `manual-flip` | 1.0.0 | git | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | No upstream license declared | commit `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` |
| `starrail-events` | 1.1.0 | git | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | No upstream license declared | commit `7b39b09f7d8fd8028ac544e3821ca344b4036cca` |
| `balatro-safety` | 1.0.0 | git | [Zei33/balatro-safety-balamod](https://github.com/Zei33/balatro-safety-balamod) | Unspecified | commit `33908ec744c32eacf7674daf3857e75989f072a4` |
| `deselect-all` | 1.0.0 | git | [Zei33/deselect-all-balamod](https://github.com/Zei33/deselect-all-balamod) | Unspecified | commit `5c996fca3196ef5962b0571ffdb85f98d9801a31` |
| `amplified-screen-shake` | 1.0.1 | git | [developerrowan/amplifiedscreenshake](https://github.com/developerrowan/amplifiedscreenshake) | Unspecified | commit `06bd5157fbe72c4aba5a3ed7602d5647d08889e5` |
| `gay` | 0.6.9 | git | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | No upstream license declared | commit `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` |
| `themed-jokers-retriggered` | 0.1.0 | git | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | No upstream license declared | commit `4215491dffe2ab17f403f32cfedc7fa32617021c` |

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

`rehash_main.py` converted 33 packages to bucket contract v2 on 2026-11-24 (UTC)
(the table below lists only the packages still in the bucket after the
2026-12-15 removal).
Each archive was verified against its old SHA-256 pin before `modn catalog hash`
printed its BLAKE3 pin. Git-only records keep their commit pin and have no archive digest.

| Package | Old SHA-256 | New BLAKE3 |
| --- | --- | --- |
| `balatro/lovely` | `7f481f984ab8ee633c90ce18220c88a2da8f93ca86b6c3e3ff70a725c05807ab` | `c811206f1421ece0ce272edd243364b908bfbd3f1062355b5c5cc35af7f2a4ac` |
| `balatro/steamodded` | git source | git commit pin |
| `cyberpunk-2077/archivexl` | `25d0493a1b3e8ec4c26b7144a4d8f1a1def4d6dc840fff94b4c91c908583da09` | `cbf137f3123ff10eaf008e9953ebb67f2dc6bcd500a7073d837f29a5ed0176f4` |
| `cyberpunk-2077/better-loot-markers` | `e0f77b22e12f913929b31baa0e442833ae9c9a196718d3bb5bf4a9cd15cb3d49` | `12ead61dcd18d058da81f48c28c45fdf1554b545b092ebd6d676ed6bde007fe0` |
| `cyberpunk-2077/cet` | `2e52be4ed431fad787e64ecbf75db346b4224577d2b89894912bc3f159020e73` | `8b81ebcd75af7c8322cb2fa06ddd3e00bc77cd3eb84b0cd7fcb1e36563d86dd7` |
| `cyberpunk-2077/codeware` | `269b65b8b97d26ea85d4516f5eb34c01a19dc85e299be57fb4f764e16c164dd2` | `28785048cf3152bc73aff7b2ad4a37f20cbf8a46a75c0d33b6fb563da882afdd` |
| `cyberpunk-2077/input-loader` | `6b420ba1e27b2e13c275a576a37a17d48771a0d35e52731f08e3584444a3e2b9` | `16213be32efbb5794ed37bb4ea7b316c778562bfdad31d119fb85569b7792fff` |
| `cyberpunk-2077/mod-settings` | `b9488daa7da85c0430853df4570dbf94dd768d11c4dabee97d732072746d40e7` | `77a58eb48fdcddec17fe51d27fbcdaae3d10ed3c9c321dbcbbeca28c815bf3c4` |
| `cyberpunk-2077/red4ext` | `b9ae4351f547f90af58dfbf7445d45c55cd5ba24fbee27fb16fb5d91e9df621e` | `0702ab607c8269acdd3ad7113bddf950118714824a08459b3e5d9a766bcfb9c4` |
| `cyberpunk-2077/redscript` | `882c57a80b07e453bc8a34cd8430f460aceed789581de8743638e19dcfb7936f` | `dc1e6b17595832d5c95b72ac3f3ef596688827a93588c58fe474db5617ad608e` |
| `cyberpunk-2077/tweakxl` | `a7c39b769e6c51d9f27412a101fb87e6a1fb8452f0e37ee0d1d1f3f44e656fa8` | `f716680cfd41458f43a808697d2b96e3f1f0a6881992b5fcc95d0fe6894bbf45` |

## Images

On 2026-12-29, 18 of 83 packages got images in `media`. Each URL points to a file in the
author's own repository at the commit that the package pins. The bucket holds no copy.
`modn catalog pin-image` computed each pin. Screenshots show the game with the mod.

| Package | Images, thumbnail first | Repository licence |
| --- | --- | --- |
| `amplified-screen-shake` | `preview.png` | MIT |
| `balatro-multiplayer-api` | `icon.png` | GPL-3.0 |
| `balatro-multiplayer-pvp` | `icon.png` | GPL-3.0 |
| `brainstorm` | `Assets/BrainstormLogo.jpg` | MPL-2.0 |
| `cardsharp` | `docs/cards.jpg`, `docs/blinds.jpg`, `docs/edit.jpg` | MIT |
| `cartomancer` | `git-assets/deck-pile.jpg`, `git-assets/stackable-cards.jpg`, `git-assets/peek-shop.jpg`, `git-assets/blinds-info.jpg` | GPL-3.0 |
| `debug-plus` | `assets/2x/modicon.png` | MPL-2.0 |
| `deck-inversion-challenge-config` | `screenshots/gameplay2.png`, `screenshots/gameplay1.png` | GPL-3.0 |
| `dismiss-alert` | `assets/2x/icon.png` | GPL-3.0 |
| `flush-hotkeys` | `banner.gif` | MIT |
| `foresight` | `docs/filter-editor.jpg`, `docs/crystal-ball.jpg`, `docs/save-states.jpg` | MIT |
| `harambes-chosen` | `assets/github/description.webp` | MIT |
| `joker-display` | `examples/example_3.png`, `examples/example_1.png` | GPL-3.0 |
| `malverk` | `assets/2x/modicon.png` | GPL-3.0 |
| `one-too-many-api` | `preview/4.jpg`, `preview/5.jpg` | MIT |
| `redux-arcanum` | `art/alchemical_1_menu.png`, `art/booster_menu.png`, `art/jokers_menu.png` | GPL-3.0 |
| `system-clock` | `assets/2x/icon.png` | GPL-3.0 |
| `typist` | `assets/controller-hints.png` | GPL-3.0 |

These packages have no image:

- The repository has no licence file: `badlatro`, `balatro-draft`, `balatro-plus`, `balatro-stats`, `balatroman`, `card-back-injection`, `date-alive`, `distro`, `faint-disarray`, `fantoms-preview`, `gay`, `go-to-bed-minty`, `house-of-hearts`, `jank-jonklers`, `joker-evolution`, `joker-sell-value`, `left-tags`, `manual-flip`, `math-blinds`, `milatro`, `mor-jokers`, `more-fluff`, `neow-blessings`, `opandoras-box`, `planet-x`, `plus-joker`, `re-blue-stake`, `sculio`, `sdm0s-stuff`, `shop-curator`, `simple-fps-display`, `starrail-events`, `sticky-fingers`, `themed-jokers-retriggered`, `better-loot-markers` (audited 2027-01-02; see [License provenance audit](#license-provenance-audit-2027-01-02)).
- The repository has a custom licence, not a standard one: `menthol`, `re-unlock-all`, `spectrum-framework`.
- The picture copies or imitates artwork of the game: `blueprint`, `card-sleeves`, `d6-jokers`, `handy`, `mikas-mod-collection`, `stickers-always-shown`.
- The picture shows characters of another franchise: `balaquints`.
- The author hosts the README images outside the repository, so their licence is unclear: `balatro-safety`, `dealers-choice`, `deselect-all`, `mod-settings`, `redscript`.
- The repository has no image: `lovely`, `saturn`, `spectral-recolours`, `survival`, `archivexl`, `cet`, `codeware`, `input-loader`, `red4ext`, `tweakxl`.
- The only Steamodded image is a photo of a cat: `steamodded`. At the pinned commit, `icon.png` is a tabby cat in a cat tree. `Steamodded/Wiki` `icon.png`, the docs site favicon and the GitHub organization avatar use the same photo. The other images in `Steamodded/smods` are `assets/cat.png`, small UI sprite sheets, and `libs/nativefs/icon.png` from a vendored library. `Steamodded/examples` has no Steamodded logo. No suitable official Steamodded image exists, so `media` is omitted.
- The repository has only texture sheets, which can hold game artwork: `deluxe-consumables`, `lynverse-jokers`, `six-suits`.
- The only image is a 28 MB GIF, over the 8 MiB limit: `planet-card-cash-out`.

## License provenance audit (2027-01-02)

This audit ran on 2027-01-02 (UTC). It covered the 35 packages that have no
upstream license file: 34 Balatro packages and 1 Cyberpunk 2077 package
(`better-loot-markers`). For each package, the audit queried the GitHub REST
API `.license` field, the root tree, the full recursive tree, the README, the
mod metadata JSON, `lovely.toml` and the Lua headers. It checked the pinned
commit (or the pinned release for `better-loot-markers`) and the default-branch
HEAD.

Result: 0 of 35 packages declare an upstream license at the pinned commit or at
the default-branch HEAD. No repository returned 404, and no repository is
archived. One repository redirects: `blizzowx/balatro---themed-jokers` resolves
to `BlizzowX/Balatro---Themed-Jokers---OUTDATED`.

Bucket contract v2 defines no `license` field for package manifests
(`mods/<game>/<id>.json`). Adding this field needs a Modn schema change and a
`min_modn_version` bump. This change edits no manifest, and every audited
package keeps `redistributable: false`.

In the table, `Pin` is the manifest version or release tag, `Pinned commit` is
the resolved commit SHA, and `Default-branch HEAD` lists the default branch, its
HEAD SHA and the HEAD result. All 35 rows record `No upstream license declared`.

| Package | Game | Upstream | Pin | Pinned commit | Default-branch HEAD | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `badlatro` | balatro | [CrazyCat911/Badlatro](https://github.com/CrazyCat911/Badlatro) | `0.0.1~ALPHA` | `d46ef89dbebc58c6b68c6b54b2e1659245d94933` | `master` `d46ef89dbebc58c6b68c6b54b2e1659245d94933`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `Badlatro.json`, `README.md` and `main.lua` have no license text. |
| `balatro-draft` | balatro | [thaeta-of-diamonds/Balatro-Draft](https://github.com/thaeta-of-diamonds/Balatro-Draft) | `1.0.0dev` | `7ae347d055380132ae42a926d6bd8ef0a4abb364` | `main` `7ae347d055380132ae42a926d6bd8ef0a4abb364`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `data.json`, `README.md` and Lua headers have no license text. |
| `balatro-plus` | balatro | [SomeCoder99/balatro-plus](https://github.com/SomeCoder99/balatro-plus) | `1.0.2-a` | `6ebf7156012481242adc0d9e12537dcf387173f1` | `main` `6ebf7156012481242adc0d9e12537dcf387173f1`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `balatro-plus.json`, `.emmyrc.json`, `README.md` and `config.lua` have no license text. |
| `balatro-stats` | balatro | [jagodben/Balatro-Record-Stats-Mod](https://github.com/jagodben/Balatro-Record-Stats-Mod) | `0.3.0` | `3823684318cf1774e798c6248e98da88b3530b7c` | `master` `3823684318cf1774e798c6248e98da88b3530b7c`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `BalatroStats.json`, `README.md` and Lua headers have no license text. |
| `balatroman` | balatro | [Gahxzafe/I-wanna-be-the-balatroman](https://github.com/Gahxzafe/I-wanna-be-the-balatroman) | `0` | `6befea90e3c6620007dfae58eeca0de9dfba2930` | `main` `6befea90e3c6620007dfae58eeca0de9dfba2930`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no README exists; no license path; `.license` null; `balatroman.json` and `main.lua` have no license text. |
| `card-back-injection` | balatro | [Ken-Shi/Balatro_CardBackInjection](https://github.com/Ken-Shi/Balatro_CardBackInjection) | `2.1.1` | `96eea64a8734f243e9004bb138d4f501e487b769` | `main` `96eea64a8734f243e9004bb138d4f501e487b769`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `manifest.json` and `README.md` have no license text; nested `CardBackInjection/CardBackInjection.lua` header has no license. |
| `date-alive` | balatro | [snowylight/datealivebalatro](https://github.com/snowylight/datealivebalatro) | `1.4.0a` | `6dc6e3b95ab0cffa3d18945e92c198f725347473` | `steamodded1.0.0` `6dc6e3b95ab0cffa3d18945e92c198f725347473`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `datealive.json`, `README.md` and `datealive.lua` have no license text; canonical repo `snowylight/DatealiveBalatro`. |
| `distro` | balatro | [dvrp0/distro](https://github.com/dvrp0/distro) | `1.0.0` | `ecfb89c04be88f43633b88f3ee9f24c50bc7e510` | `main` `ecfb89c04be88f43633b88f3ee9f24c50bc7e510`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; no manifest JSON; `lovely.toml`, `README.md` and Lua headers have no license text. |
| `faint-disarray` | balatro | [overajhe92e/isos-hellishlandfill](https://github.com/overajhe92e/isos-hellishlandfill) | `0.0.0-redo` | `88d78841096b6c3517777ef4df28e2cf8aedbb48` | `main` `88d78841096b6c3517777ef4df28e2cf8aedbb48`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `ocstobalatro.json`, `README.md` and Lua headers have no license text. |
| `fantoms-preview` | balatro | [Fantom-Balatro/Fantoms-Preview](https://github.com/Fantom-Balatro/Fantoms-Preview) | `2.5.0` | `ade1c0d89b80133ca8c569e948fb86c149296c4c` | `main` `ade1c0d89b80133ca8c569e948fb86c149296c4c`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no README exists; no license path; `.license` null; `FantomsPreview.json`, `lovely.toml` and Lua headers have no license text. |
| `gay` | balatro | [heyimkyu/balatro-gay](https://github.com/heyimkyu/balatro-gay) | `0.6.9` | `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448` | `main` `0d85ac03c23cb49c3b7bd2fb4ea6777eb5d6a448`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `manifest.json`, `README.md` and `main.lua` have no license text; canonical repo `HeyImKyu/balatro-gay`. |
| `go-to-bed-minty` | balatro | [wingedcatgirl/Go-To-Bed--Minty](https://github.com/wingedcatgirl/Go-To-Bed--Minty) | `1.1.1` | `3899f54f00c67a8ffd4191cd3bb07b1ecacc2ac4` | `main` `3899f54f00c67a8ffd4191cd3bb07b1ecacc2ac4`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `gotobed.json`, `lovely.toml`, `README.md` and Lua headers have no license text. |
| `house-of-hearts` | balatro | [plagger7/house-of-hearts](https://github.com/plagger7/house-of-hearts) | `1.8.2` | `791e3c308d982e2340ce5b6e376ae56dd3cf37c1` | `master` `791e3c308d982e2340ce5b6e376ae56dd3cf37c1`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `HouseOfHearts.json`, `README.md` and Lua headers have no license text; canonical repo `PLagger7/House-of-Hearts`. |
| `jank-jonklers` | balatro | [SpikeOf2010/JankJonklers](https://github.com/SpikeOf2010/JankJonklers) | `0.21` | `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6` | `main` `320aa5d8b92f10e1da3d13ba7c27dedf560ab0c6`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `manifest.json`, `README.md`, Lua, JS and HTML files have no license text; canonical repo `spikeof2010/JankJonklers`. |
| `joker-evolution` | balatro | [SDM0/Joker-Evolution](https://github.com/SDM0/Joker-Evolution) | `1.2.3d` | `0522c57ad6db4de383e1bfc838c5fad0a2acd46b` | `main` `0522c57ad6db4de383e1bfc838c5fad0a2acd46b`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `lovely.toml`, `README.md` and Lua headers have no license text; README mentions only the card names "Pilot's License" and "Driver's License". |
| `joker-sell-value` | balatro | [OppositeWolf770/JokerSellValue](https://github.com/OppositeWolf770/JokerSellValue) | `1.3.0` | `418806fc7554c20ed29266a991e96e3be483a861` | `main` `418806fc7554c20ed29266a991e96e3be483a861`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `metadata.json`, `README.md` and `JokerSellValue.lua` have no license text. |
| `left-tags` | balatro | [andy-balatro/Left-Tags](https://github.com/andy-balatro/Left-Tags) | `1.3.0` | `dcd66098d06bc20c1cf0e97cfde75be95dc8dd48` | `main` `dcd66098d06bc20c1cf0e97cfde75be95dc8dd48`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; no manifest JSON; `lovely.toml`, `README.md` and Lua headers have no license text. |
| `manual-flip` | balatro | [SSYANGCHN/ManualFlip](https://github.com/SSYANGCHN/ManualFlip) | `1.0.0` | `e261b4b7c21c7c0692c2ceef9aaf58c889399c81` | `master` `e261b4b7c21c7c0692c2ceef9aaf58c889399c81`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `ManualFlip.json`, `README.md` and `ManualFlip.lua` have no license text; canonical repo `ssyangchn/ManualFlip`. |
| `math-blinds` | balatro | [Bazinga9000/MathBlinds](https://github.com/Bazinga9000/MathBlinds) | `1.0.0` | `8807e864055b5f1c2f8e5c99c3b0dbde68d7bef8` | `main` `8807e864055b5f1c2f8e5c99c3b0dbde68d7bef8`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; no manifest JSON; `lovely.toml`, `README.md` and `MathBlinds.lua` have no license text. |
| `milatro` | balatro | [milankapitein/milatro-mod](https://github.com/milankapitein/milatro-mod) | `1.1.0` | `388996717a45404d0078eaa8ff6345d220dd5d20` | `main` `388996717a45404d0078eaa8ff6345d220dd5d20`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `milatro.json`, `README.md` and `milatro.lua` have no license text. |
| `mor-jokers` | balatro | [morpline/morjokers](https://github.com/morpline/morjokers) | `4.0.0` | `1d6514a1c8dd617d18d5d6ee0bb8c6615072d826` | `main` `1d6514a1c8dd617d18d5d6ee0bb8c6615072d826`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `manifest.json`, `lovely.toml`, `README.md` and Lua headers have no license text. |
| `more-fluff` | balatro | [notmario/MoreFluff](https://github.com/notmario/MoreFluff) | `1.9.99999` | `7743a258c2e9397f11ee54e09499e7d749b1f79f` | `main` `7743a258c2e9397f11ee54e09499e7d749b1f79f`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `MoreFluff.json`, `manifest.json`, `README.md` and `main.lua` have no license text; `MoreFluff.json` sets `"allow_redistribution": true`, which is not a license. |
| `neow-blessings` | balatro | [kjossul/NeowBlessings](https://github.com/kjossul/NeowBlessings) | `1.0.0` | `51da84d65c42bc63631a12683374e3dd02d7ad9d` | `main` `51da84d65c42bc63631a12683374e3dd02d7ad9d`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `manifest.json`, `README.md` and `neow_blessings.lua` have no license text. |
| `opandoras-box` | balatro | [ohpahn/opandoras-box](https://github.com/ohpahn/opandoras-box) | `1.0.0` | `290101d2b62d7d24b0cb85abb9ac411bb88ec66f` | `main` `290101d2b62d7d24b0cb85abb9ac411bb88ec66f`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `OpandorasBox.json`, `lovely.toml`, `README.md` and Lua headers have no license text; README "with permission" covers keybind code from another mod, not a license. |
| `planet-x` | balatro | [RenSnek/PlanetX](https://github.com/RenSnek/PlanetX) | `0.1.0` | `1e513574e1625bbdc96beff4b738c17d600552aa` | `main` `1e513574e1625bbdc96beff4b738c17d600552aa`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no README exists; no license path; `.license` null; `PlanetX.json` and Lua headers have no license text. |
| `plus-joker` | balatro | [msf1zz/plusjoker](https://github.com/msf1zz/plusjoker) | `1.0.0` | `564f4d4f1005e7821628e0974261a3333ad4a866` | `master` `564f4d4f1005e7821628e0974261a3333ad4a866`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `PlusJoker.json`, `readme.md` and Lua headers have no license text. |
| `re-blue-stake` | balatro | [wingedcatgirl/re-Blue-Stake](https://github.com/wingedcatgirl/re-Blue-Stake) | `0.2.1` | `96b52f714219c6a90298b59ac00b2631ac6be7a4` | `main` `96b52f714219c6a90298b59ac00b2631ac6be7a4`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `reblue.json`, `lovely.toml`, `README.md` and Lua headers have no license text. |
| `sculio` | balatro | [crmykybord/Sculio](https://github.com/crmykybord/Sculio) | `1.8.1` | `9547f8d743d0285414792ecde3b2646ce95a127c` | `main` `9547f8d743d0285414792ecde3b2646ce95a127c`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `Sculio.json`, `README.md` and `Sculio.lua` have no license text. |
| `sdm0s-stuff` | balatro | [SDM0/SDM_0-s-Stuff](https://github.com/SDM0/SDM_0-s-Stuff) | `1.7.3a` | `3a0e52b671c71911bfd8780a21450db0a94f9b72` | `main` `3a0e52b671c71911bfd8780a21450db0a94f9b72`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `SDM_0-s-Stuff.json`, `lovely.toml`, `README.md` and Lua headers have no license text; `SDM_0-s-Stuff.json` sets `"allow_redistribution": true`, which is not a license. |
| `shop-curator` | balatro | [BaconRollz14/balatro-shop-curator](https://github.com/BaconRollz14/balatro-shop-curator) | `1.2.0` | `7a0ce3df12538ad46ab68cd7cb9945ac0282e4df` | `main` `7a0ce3df12538ad46ab68cd7cb9945ac0282e4df`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `ShopCurator.json`, `README.md` and Lua headers have no license text. |
| `simple-fps-display` | balatro | [RakibRyan/simple-fps-display-balatro](https://github.com/RakibRyan/simple-fps-display-balatro) | `1.0.0` | `245cb8408918bb12fb8c48b032a7c3c5fd38d2ab` | `master` `245cb8408918bb12fb8c48b032a7c3c5fd38d2ab`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no README exists; no license path; `.license` null; `mod.json` and `main.lua` have no license text. |
| `starrail-events` | balatro | [snowylight/starrailevents](https://github.com/snowylight/starrailevents) | `1.1.0` | `7b39b09f7d8fd8028ac544e3821ca344b4036cca` | `main` `7b39b09f7d8fd8028ac544e3821ca344b4036cca`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `Starrailevents.json`, `README.md` and `Starrailevents.lua` have no license text; canonical repo `snowylight/Starrailevents`. |
| `sticky-fingers` | balatro | [eramdam/sticky-fingers](https://github.com/eramdam/sticky-fingers) | `1.4.1` | `4a73d330ccf6c1684d63292148db2745eaf368a6` | `main` `4a73d330ccf6c1684d63292148db2745eaf368a6`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: no license path; `.license` null; `touch-mode.json`, `README.md` and Lua headers have no license text; README disclaimer assigns code to LocalThunk/Playstack Games and grants no license. |
| `themed-jokers-retriggered` | balatro | [blizzowx/balatro---themed-jokers](https://github.com/blizzowx/balatro---themed-jokers) | `0.1.0` | `4215491dffe2ab17f403f32cfedc7fa32617021c` | `main` `4215491dffe2ab17f403f32cfedc7fa32617021c`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: upstream redirects to `BlizzowX/Balatro---Themed-Jokers---OUTDATED` (not archived; pinned commit reachable); no license path; `Themed Jokers Retriggered.json`, `readme.md` and `main.lua` have no license text. |
| `better-loot-markers` | cyberpunk-2077 | [rodikh/BetterLootMarkers-Cyberpunk-mod](https://github.com/rodikh/BetterLootMarkers-Cyberpunk-mod) | release tag `1.4.1` | `3b59bd67d02aeefa82c1142847f4c94ad54e2598` | `master` `3b59bd67d02aeefa82c1142847f4c94ad54e2598`: No upstream license declared; tree matches pinned; `.license` null | No upstream license declared at pinned commit: release tag `1.4.1` resolves to this commit; no license path; `README.md`, `init.lua` and release ZIP `BetterLootMarkers-1.4.1.zip` have no license file or text. |
