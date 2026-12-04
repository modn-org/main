# Balatro Repository Candidates & Audit Status

Status values used across discovery passes (`2026-12-04`):
- **APPROVED**: Inspected live on GitHub, active, regular-file-only tree, no prohibited executable/save payloads, valid root `lovely.toml` or Steamodded/Lovely manifest, and included in `mods/balatro/*.json` on branch `balatro/add-community-mods`.
- **FEASIBLE**: Clean repository structure/metadata verified, suitable for a later bucket batch once dependencies or release-cycle prerequisites are ready.
- **BLOCKED**: Blocked by a known technical/contract constraint (e.g., `.ps1` build/release scripts blocked by `EXECUTABLE_PAYLOAD` pending issue #294, Git submodules `160000` / non-regular entries, or uncataloged external dependencies).
- **REJECTED**: Archived repository, prohibited binary/script payload without a safe path, or non-mod/data-only JSON without a supported `lovely.toml` or mod manifest.
- **WAITING**: Held back from immediate push due to an environment URL filter or pending upstream/release check.
- **UNVERIFIED**: Extracted from `awesome-balatro` or mentioned in search/notes without a completed live tree/manifest inspection in this pass.
| Upstream Repo | Status | Notes |
| --- | --- | --- |
| [https://github.com/nh6574/JokerDisplay](https://github.com/nh6574/JokerDisplay) | APPROVED | `joker-display` (`2.0.9`) @ `6fc0fcaa4768ad2b1fb8c3acfed6268182a06e8c` |
| [https://github.com/SleepyG11/HandyBalatro](https://github.com/SleepyG11/HandyBalatro) | APPROVED | `handy` (`2.0.8`) @ `3febfc63056062269ded8648273d6cc4987c19f7` |
| [https://github.com/larswijn/CardSleeves](https://github.com/larswijn/CardSleeves) | APPROVED | `card-sleeves` (`1.9.4`) @ `f655dfc5687c84592dcd558b49e2bd06a61a74eb` |
| [https://github.com/OceanRamen/Saturn](https://github.com/OceanRamen/Saturn) | APPROVED | `saturn` (`0.2.2-E-ALPHA`) @ `f74be8305d871af5ecd3467ab6c88591732d8919` |
| [https://github.com/WilsontheWolf/DebugPlus](https://github.com/WilsontheWolf/DebugPlus) | APPROVED | `debug-plus` (`1.6.0~dev`) @ `77e494b68126ef77a2f3c6cea8f025fc577004f9` |
| [https://github.com/notmario/MoreFluff](https://github.com/notmario/MoreFluff) | APPROVED | `more-fluff` (`1.9.99999`) @ `7743a258c2e9397f11ee54e09499e7d749b1f79f` |
| [https://github.com/SDM0/SDM_0-s-Stuff](https://github.com/SDM0/SDM_0-s-Stuff) | APPROVED | `sdm0s-stuff` (`1.7.3a`) @ `3a0e52b671c71911bfd8780a21450db0a94f9b72` |
| [https://github.com/crmykybord/Sculio](https://github.com/crmykybord/Sculio) | APPROVED | `sculio` (`1.7.7`) @ `726891eb7289a3af84c47c82dc0c210efe062afe` |
| [https://github.com/Agoraaa/FlushHotkeys](https://github.com/Agoraaa/FlushHotkeys) | APPROVED | `flush-hotkeys` (`1.0.7`) @ `2f0a91f31a68934fa4784d4718aa4a5afc583c83` |
| [https://github.com/Fantom-Balatro/Fantoms-Preview](https://github.com/Fantom-Balatro/Fantoms-Preview) | APPROVED | `fantoms-preview` (`2.5.0`) @ `ade1c0d89b80133ca8c569e948fb86c149296c4c` |
| [https://github.com/SomeCoder99/balatro-plus](https://github.com/SomeCoder99/balatro-plus) | APPROVED | `balatro-plus` (`1.0.2-a`) @ `6ebf7156012481242adc0d9e12537dcf387173f1` |
| [https://github.com/SirMaiquis/Balatro-Stickers-Always-Shown](https://github.com/SirMaiquis/Balatro-Stickers-Always-Shown) | APPROVED | `stickers-always-shown` (`1.4.0`) @ `8bc6d74796aee5e78e817591ea42575099519964` |
| [https://github.com/Aurelius7309/SixSuits](https://github.com/Aurelius7309/SixSuits) | APPROVED | `six-suits` (`1.2.1`) @ `d2044ee3590d7598cc9e4df6739aa8e3ee4b1258` |
| [https://github.com/SDM0/Joker-Evolution](https://github.com/SDM0/Joker-Evolution) | APPROVED | `joker-evolution` (`1.2.3d`) @ `0522c57ad6db4de383e1bfc838c5fad0a2acd46b` |
| [https://github.com/thaeta-of-diamonds/Balatro-Draft](https://github.com/thaeta-of-diamonds/Balatro-Draft) | APPROVED | `balatro-draft` (`1.0.0dev`) @ `7ae347d055380132ae42a926d6bd8ef0a4abb364` |
| [https://github.com/Breezebuilder/DismissAlert](https://github.com/Breezebuilder/DismissAlert) | APPROVED | `dismiss-alert` (`1.0.0`) @ `391f0d848d8d2ae8739c55d239fa0125b222338b` |
| [https://github.com/Balatro-Multiplayer/BalatroMultiplayerAPI](https://github.com/Balatro-Multiplayer/BalatroMultiplayerAPI) | APPROVED | `balatro-multiplayer-api` (`1.0.8`) @ `8e106e2feb33d2fd8817a7fe9b0d9f058e9b3500` |
| [https://github.com/Balatro-Multiplayer/BalatroMultiplayerPvP](https://github.com/Balatro-Multiplayer/BalatroMultiplayerPvP) | APPROVED | `balatro-multiplayer-pvp` (`1.0.8`) @ `9e54f17178ceea7ec7bf5d96e11d70a8a4f0a8f2` |
| [https://github.com/Eremel/Malverk](https://github.com/Eremel/Malverk) | APPROVED | `malverk` (`1.1.5`) @ `6eebce050a591e80bc4962f30d200a718ac68943` (enabled after `module.lua` `0.4.0` `settings*` fix) |
| [https://github.com/stupxd/Cartomancer](https://github.com/stupxd/Cartomancer) | APPROVED | `cartomancer` (`4.17.9`) @ `f328d4684c9e404062cff840b7a8b5e815a61e1f` |
| [https://github.com/stupxd/Blueprint](https://github.com/stupxd/Blueprint) | APPROVED | `blueprint` (`3.3.3`) @ `0d900d8bde09f8685f1e0df823a243bf122f8ea8` |
| [https://github.com/OceanRamen/Brainstorm](https://github.com/OceanRamen/Brainstorm) | APPROVED | `brainstorm` (`1.1.0-alpha`) @ `9a8fd6a0b9db081087c3359f7fdb9326e58503f9` |
| [https://github.com/Breezebuilder/SystemClock](https://github.com/Breezebuilder/SystemClock) | APPROVED | `system-clock` (`1.7.1`) @ `be74324220b42f066309dbb9edbbfd45453435d7` |
| [https://github.com/kasimeka/balatro-typist-mod](https://github.com/kasimeka/balatro-typist-mod) | APPROVED | `typist` (`2.3.0`) @ `5aff78725b1e27c0c9c3233e331ff44bc2af0a78` |
| [https://github.com/eramdam/sticky-fingers](https://github.com/eramdam/sticky-fingers) | APPROVED | `sticky-fingers` (`1.4.1`) @ `4a73d330ccf6c1684d63292148db2745eaf368a6` |
| [https://github.com/ohpahn/opandoras-box](https://github.com/ohpahn/opandoras-box) | APPROVED | `opandoras-box` (`1.0.0`) @ `290101d2b62d7d24b0cb85abb9ac411bb88ec66f` |
| [https://github.com/OppositeWolf770/JokerSellValue](https://github.com/OppositeWolf770/JokerSellValue) | APPROVED | `joker-sell-value` (`1.3.0`) @ `418806fc7554c20ed29266a991e96e3be483a861` |
| [https://github.com/wingedcatgirl/SpectrumFramework](https://github.com/wingedcatgirl/SpectrumFramework) | APPROVED | `spectrum-framework` (`1.0.0~BETA-20250904`) @ `ad536b5e738daaa555bca899377aef183924924b` |
| [https://github.com/wingedcatgirl/re-Unlock-All](https://github.com/wingedcatgirl/re-Unlock-All) | APPROVED | `re-unlock-all` (`1.1.2`) @ `3d7a193197a16d3a9dd075dd18bd1c53afc0726b` |
| [https://github.com/milankapitein/milatro-mod](https://github.com/milankapitein/milatro-mod) | APPROVED | `milatro` (`1.1.0`) @ `388996717a45404d0078eaa8ff6345d220dd5d20` |
| [https://github.com/wingedcatgirl/Menthol](https://github.com/wingedcatgirl/Menthol) | APPROVED | `menthol` (`1.0.1~BETA-20260802`) @ `84df1e43cb44eefc8c57c0efae120e2580e6d487` |
| [https://github.com/antler5/Balatro-Planet-Card-Cash-Out-Mod](https://github.com/antler5/Balatro-Planet-Card-Cash-Out-Mod) | APPROVED | `planet-card-cash-out` (`1.0.0`) @ `06072e2e36eeaa2a4213c3cbcfbf2f31c5032436` |
| [https://github.com/ErikDombi/Cardsharp](https://github.com/ErikDombi/Cardsharp) | APPROVED | `cardsharp` (`1.0.1`) @ `7f824f02a9bf34846906de968ac59612d4eb7bec` |
| [https://github.com/mysteryAftermath/dealers-choice](https://github.com/mysteryAftermath/dealers-choice) | APPROVED | `dealers-choice` (`1.1.0`) @ `f26ae58aa5968e6c930dbebbaa3fb760b0f6a9fe` |
| [https://github.com/wingedcatgirl/Go-To-Bed--Minty](https://github.com/wingedcatgirl/Go-To-Bed--Minty) | APPROVED | `go-to-bed-minty` (`1.1.1`) @ `3899f54f00c67a8ffd4191cd3bb07b1ecacc2ac4` |
| [https://github.com/RenSnek/PlanetX](https://github.com/RenSnek/PlanetX) | APPROVED | `planet-x` (`0.1.0`) @ `1e513574e1625bbdc96beff4b738c17d600552aa` |
| [https://github.com/jagodben/Balatro-Record-Stats-Mod](https://github.com/jagodben/Balatro-Record-Stats-Mod) | APPROVED | `balatro-stats` (`0.3.0`) @ `3823684318cf1774e798c6248e98da88b3530b7c` |
| [https://github.com/RakibRyan/simple-fps-display-balatro](https://github.com/RakibRyan/simple-fps-display-balatro) | APPROVED | `simple-fps-display` (`1.0.0`) @ `245cb8408918bb12fb8c48b032a7c3c5fd38d2ab` |
| [https://github.com/ErikDombi/Foresight](https://github.com/ErikDombi/Foresight) | APPROVED | `foresight` (`1.0.0`) @ `31dabff7deb939c79db92eb054006da01d5d5507` |
| [https://github.com/BaconRollz14/balatro-shop-curator](https://github.com/BaconRollz14/balatro-shop-curator) | APPROVED | `shop-curator` (`1.2.0`) @ `7a0ce3df12538ad46ab68cd7cb9945ac0282e4df` |
| [https://github.com/overajhe92e/isos-hellishlandfill](https://github.com/overajhe92e/isos-hellishlandfill) | APPROVED | `faint-disarray` (`0.0.0-redo`) @ `88d78841096b6c3517777ef4df28e2cf8aedbb48` |
| [https://github.com/wingedcatgirl/re-Blue-Stake](https://github.com/wingedcatgirl/re-Blue-Stake) | APPROVED | `re-blue-stake` (`0.2.1`) @ `96b52f714219c6a90298b59ac00b2631ac6be7a4` |
| [https://github.com/CrazyCat911/Badlatro](https://github.com/CrazyCat911/Badlatro) | APPROVED | `badlatro` (`0.0.1~ALPHA`) @ `d46ef89dbebc58c6b68c6b54b2e1659245d94933` |
| [https://github.com/Gahxzafe/I-wanna-be-the-balatroman](https://github.com/Gahxzafe/I-wanna-be-the-balatroman) | APPROVED | `balatroman` (`0`) @ `6befea90e3c6620007dfae58eeca0de9dfba2930` |
| [https://github.com/andy-balatro/Left-Tags](https://github.com/andy-balatro/Left-Tags) | APPROVED | `left-tags` (`1.2.1`) @ `2a596f7e9d5e603d9aa44fb18679eaa463f51692` |
| [https://github.com/msf1zz/plusjoker](https://github.com/msf1zz/plusjoker) | APPROVED | `plus-joker` (`1.0.0`) @ `564f4d4f1005e7821628e0974261a3333ad4a866` |
| [https://github.com/adambennett/balatro-deckcreator](https://github.com/adambennett/balatro-deckcreator) | APPROVED | `deck-creator` (`1.2.2`) @ `676f4d4a47d743e572413eb50dad63febacd93c9` |
| [https://github.com/AkitaAttribute/IncreaseJokerCap](https://github.com/AkitaAttribute/IncreaseJokerCap) | APPROVED | `increase-joker-cap` (`1.0.0`) @ `156cb0776663e8dce45531e2210551384ba27eb5` |
| [https://github.com/AkitaAttribute/IncreaseSoulProbability](https://github.com/AkitaAttribute/IncreaseSoulProbability) | APPROVED | `increase-soul-probability` (`1.0.0`) @ `c8c257de1b710f8d96cb0654650390b12fed4d51` |
| [https://github.com/acetna/quilombo](https://github.com/acetna/quilombo) | APPROVED | `quilombo` (`1.0.0`) @ `ecc98db6a6ba901e80e2280aa21322f647ee047f` |
| [https://github.com/AlexyoTheFirst/Lynverse-Jokers](https://github.com/AlexyoTheFirst/Lynverse-Jokers) | APPROVED | `lynverse-jokers` (`2.0.0`) @ `7fb73bca58f5fbbf5a8e97a813aa28f42e288305` |
| [https://github.com/Bazinga9000/MathBlinds](https://github.com/Bazinga9000/MathBlinds) | APPROVED | `math-blinds` (`1.0.0`) @ `8807e864055b5f1c2f8e5c99c3b0dbde68d7bef8` |
| [https://github.com/Aurelius7309/Survival](https://github.com/Aurelius7309/Survival) | APPROVED | `survival` (`1.0.0`) @ `cb3b78cb347111b148646c81f82d72b0a13a45c7` |
| [https://github.com/GauntletGames-2086/D6-Jokers](https://github.com/GauntletGames-2086/D6-Jokers) | APPROVED | `d6-jokers` (`0.7.22`) @ `ac2a2ae675aa81525fefefb7d07136b307f7aa9b` |
| [https://github.com/dvrp0/distro](https://github.com/dvrp0/distro) | APPROVED | `distro` (`1.0.0`) @ `ecfb89c04be88f43633b88f3ee9f24c50bc7e510` |
| [https://github.com/Eremel/SpectralRecolours](https://github.com/Eremel/SpectralRecolours) | APPROVED | `spectral-recolours` (`1.0.0`) @ `e3f6a4d1e008118d32fc570b9796f7c4018a1557` |
| [https://github.com/Mysthaps/LobotomyCorp](https://github.com/Mysthaps/LobotomyCorp) | BLOCKED | Declares uncataloged dependency `blindexpander` |
| [https://github.com/wingedcatgirl/Bibliography](https://github.com/wingedcatgirl/Bibliography) | BLOCKED | Declares uncataloged dependency `Amulet` |
| [https://github.com/DivvyCr/Balatro-Preview](https://github.com/DivvyCr/Balatro-Preview) | BLOCKED | Git submodule (`160000`) -> `GIT_SOURCE_UNSUPPORTED_ENTRY` |
| [https://github.com/DivvyCr/Balatro-History](https://github.com/DivvyCr/Balatro-History) | BLOCKED | Git submodule (`160000`) -> `GIT_SOURCE_UNSUPPORTED_ENTRY` |
| [https://github.com/dps2004/super-balatrio-bros](https://github.com/dps2004/super-balatrio-bros) | BLOCKED | Git submodule (`160000`) -> `GIT_SOURCE_UNSUPPORTED_ENTRY` |
| [https://github.com/alex-cova/perkeoapp](https://github.com/alex-cova/perkeoapp) | BLOCKED | Non-regular entries (`120000`) -> `GIT_SOURCE_UNSUPPORTED_ENTRY` |
| [https://github.com/SirMaiquis/Balatro-FinalBoss](https://github.com/SirMaiquis/Balatro-FinalBoss) | BLOCKED | Root `create_release.ps1` (`EXECUTABLE_PAYLOAD`, tracked in issue #294) |
| [https://github.com/HuyTheKiller/SilkTouch](https://github.com/HuyTheKiller/SilkTouch) | BLOCKED | Root `make_release.ps1` (`EXECUTABLE_PAYLOAD`, tracked in issue #294) |
| [https://github.com/JCMexplains/balatro-best-hand](https://github.com/JCMexplains/balatro-best-hand) | BLOCKED | Root `release.ps1` (`EXECUTABLE_PAYLOAD`, tracked in issue #294) |
| [https://github.com/SirMaiquis/Balatro-TagManager](https://github.com/SirMaiquis/Balatro-TagManager) | BLOCKED | Root `create_release.ps1` (`EXECUTABLE_PAYLOAD`, tracked in issue #294) |
| [https://github.com/SirMaiquis/Balatro-Baldatro](https://github.com/SirMaiquis/Balatro-Baldatro) | BLOCKED | Root `create_release.ps1` (`EXECUTABLE_PAYLOAD`, tracked in issue #294) |
| [https://github.com/Flounderlul/FloundersJokers](https://github.com/Flounderlul/FloundersJokers) | BLOCKED | `.ps1` build scripts under `tools/` (`EXECUTABLE_PAYLOAD`, tracked in issue #294) |
| [https://github.com/BurntToasters/balatro-save-editor-gui](https://github.com/BurntToasters/balatro-save-editor-gui) | BLOCKED | `.ps1` build scripts (`EXECUTABLE_PAYLOAD`) & save editor tool |
| [https://github.com/bladeSk/readabletro](https://github.com/bladeSk/readabletro) | REJECTED | Executable payloads (`.cmd`, `.dll`, `.exe`) |
| [https://github.com/FunctionalNyx/Horizon](https://github.com/FunctionalNyx/Horizon) | REJECTED | `assets/pa75bPr.bat` (`EXECUTABLE_PAYLOAD`) |
| [https://github.com/3XPLwastaken/naneINF-Balatro-Modloader](https://github.com/3XPLwastaken/naneINF-Balatro-Modloader) | REJECTED | `ssl.dll` (`EXECUTABLE_PAYLOAD`) & mobile loader |
| [https://github.com/alex-cova/balatro4j](https://github.com/alex-cova/balatro4j) | REJECTED | `gradlew.bat` (`EXECUTABLE_PAYLOAD`) & Java seed searcher tool |
| [https://github.com/blake502/balatro-mobile-maker](https://github.com/blake502/balatro-mobile-maker) | REJECTED | `publish.bat` (`EXECUTABLE_PAYLOAD`) & mobile packager tool |
| [https://github.com/Dimserene/Balatro-ModpackManager](https://github.com/Dimserene/Balatro-ModpackManager) | REJECTED | `.exe`/`.dll` binaries (`EXECUTABLE_PAYLOAD`) |
| [https://github.com/FrBmt-BIGetNouf/balatro-french-translations](https://github.com/FrBmt-BIGetNouf/balatro-french-translations) | REJECTED | `Better_FR_Windows.cmd` (`EXECUTABLE_PAYLOAD`) |
| [https://github.com/AkitaAttribute/ReplaceJokers](https://github.com/AkitaAttribute/ReplaceJokers) | REJECTED | Root `jokers.json` contains card definitions rather than mod manifest |
| [https://github.com/Ch3rryC0d3r/JokerDeck](https://github.com/Ch3rryC0d3r/JokerDeck) | REJECTED | Root `ver.json` contains version only (no mod `id`/`main_file`) |
| [https://github.com/SpectralPack/Talisman](https://github.com/SpectralPack/Talisman) | REJECTED | Archived repository |
| [https://github.com/AlexDavies8/balatro-mods](https://github.com/AlexDavies8/balatro-mods) | REJECTED | Archived repository |
| [https://github.com/AutumnMood924/AutumnMoodMechanics](https://github.com/AutumnMood924/AutumnMoodMechanics) | REJECTED | Archived repository |
| [https://github.com/AutumnMood924/TheAutumnCircus](https://github.com/AutumnMood924/TheAutumnCircus) | REJECTED | Archived repository |
| [https://github.com/Toeler/Balatro-HandPreview](https://github.com/Toeler/Balatro-HandPreview) | FEASIBLE | Clean Lua/lovely repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/Kooluve/Better-Mouse-And-Gamepad](https://github.com/Kooluve/Better-Mouse-And-Gamepad) | FEASIBLE | Clean Lua/lovely repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/JupiterianSoul/Balatro-Overhaul](https://github.com/JupiterianSoul/Balatro-Overhaul) | FEASIBLE | Active online mod repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/Zei33/balatro-safety-steamodded](https://github.com/Zei33/balatro-safety-steamodded) | FEASIBLE | Clean Steamodded mod; lacks root `.json`/`lovely.toml` |
| [https://github.com/Zei33/deselect-all-steamodded](https://github.com/Zei33/deselect-all-steamodded) | FEASIBLE | Clean Steamodded mod; lacks root `.json`/`lovely.toml` |
| [https://github.com/happinyz/BalatroFoldButton](https://github.com/happinyz/BalatroFoldButton) | FEASIBLE | Clean Lua mod; lacks root `.json`/`lovely.toml` |
| [https://github.com/NataKilar/Balatro-Wilds](https://github.com/NataKilar/Balatro-Wilds) | FEASIBLE | Clean texture pack; lacks root `.json`/`lovely.toml` |
| [https://github.com/Kastamera/SlayThePrincess](https://github.com/Kastamera/SlayThePrincess) | FEASIBLE | Clean content mod; lacks root `.json`/`lovely.toml` |
| [https://github.com/William-Z14/cursed-gifts-balatro](https://github.com/William-Z14/cursed-gifts-balatro) | FEASIBLE | Active content mod; lacks root `.json`/`lovely.toml` |
| [https://github.com/jacksoncmu/smallworld-deck-balatro](https://github.com/jacksoncmu/smallworld-deck-balatro) | FEASIBLE | Clean deck mod; lacks root `.json`/`lovely.toml` |
| [https://github.com/PixeledLobster/Quick-Hand-Selector](https://github.com/PixeledLobster/Quick-Hand-Selector) | FEASIBLE | Clean Lua mod; lacks root `.json`/`lovely.toml` |
| [https://github.com/PixeledLobster/balatro-alternative-speed-toggle](https://github.com/PixeledLobster/balatro-alternative-speed-toggle) | FEASIBLE | Clean Lua mod; lacks root `.json`/`lovely.toml` |
| [https://github.com/RakibRyan/always-show-seed-rekindled-balatro](https://github.com/RakibRyan/always-show-seed-rekindled-balatro) | FEASIBLE | Clean Lua mod; lacks root `.json`/`lovely.toml` |
| [https://github.com/RakibRyan/exit-button-rekindled-balatro](https://github.com/RakibRyan/exit-button-rekindled-balatro) | FEASIBLE | Clean Lua mod; lacks root `.json`/`lovely.toml` |
| [https://github.com/Sciman101/AllJokersChallenge](https://github.com/Sciman101/AllJokersChallenge) | FEASIBLE | Clean repo (`README.md`); lacks root `.json`/`lovely.toml` |
| [https://github.com/CeruleanKay/sharpcards](https://github.com/CeruleanKay/sharpcards) | FEASIBLE | Clean texture repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/svrnm/balatro-otel](https://github.com/svrnm/balatro-otel) | FEASIBLE | Clean telemetry/mod repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/ayla6/balatro-traducao-pt-br](https://github.com/ayla6/balatro-traducao-pt-br) | FEASIBLE | Clean PT-BR translation; lacks root `.json`/`lovely.toml` |
| [https://github.com/AbhinavR314/BalatroOlympus](https://github.com/AbhinavR314/BalatroOlympus) | FEASIBLE | Clean `olympus.lua` repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/AiksiLotl/Pauper-Deck](https://github.com/AiksiLotl/Pauper-Deck) | FEASIBLE | Clean `PauperDeck.lua` repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/aleksxar/EclipseTextures](https://github.com/aleksxar/EclipseTextures) | FEASIBLE | Clean `EclipseTextures.lua` repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/alexse13dev/balatro-texture-packs](https://github.com/alexse13dev/balatro-texture-packs) | FEASIBLE | Clean texture repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/AlexZGreat/Ro-Balatro](https://github.com/AlexZGreat/Ro-Balatro) | FEASIBLE | Clean `Ro-Balatro.lua` repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/Amvoled/Masquerade](https://github.com/Amvoled/Masquerade) | FEASIBLE | Clean `Masquerade.lua` repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/Amvoled/Taikomochi](https://github.com/Amvoled/Taikomochi) | FEASIBLE | Clean `Taikomochi.lua` repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/ao-u/ror2funnyitems](https://github.com/ao-u/ror2funnyitems) | FEASIBLE | Clean Lua mod; lacks root `.json`/`lovely.toml` |
| [https://github.com/Ard1tion/Improved-Booster-Tarots](https://github.com/Ard1tion/Improved-Booster-Tarots) | FEASIBLE | Clean repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/ascriptmaster/Balatro-Nihility](https://github.com/ascriptmaster/Balatro-Nihility) | FEASIBLE | Clean Lua mod; lacks root `.json`/`lovely.toml` |
| [https://github.com/Aurelius7309/StylishSleeves](https://github.com/Aurelius7309/StylishSleeves) | FEASIBLE | Clean `StylishSleeves.lua` repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/AxBolduc/GreenSeal](https://github.com/AxBolduc/GreenSeal) | FEASIBLE | Clean `GreenSeal.lua` repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/balamod/balamod](https://github.com/balamod/balamod) | FEASIBLE | Balamod loader/repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/betmma/my_balatro_mods](https://github.com/betmma/my_balatro_mods) | FEASIBLE | Multi-submod repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/bryanthaboi/solatro](https://github.com/bryanthaboi/solatro) | FEASIBLE | Clean repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/cantlookback/balatrOverlay](https://github.com/cantlookback/balatrOverlay) | FEASIBLE | Clean `balatroverlay.lua` repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/CarrotonMan/balatrodarkmode](https://github.com/CarrotonMan/balatrodarkmode) | FEASIBLE | Clean texture repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/ChrisHanel/grossbalatro](https://github.com/ChrisHanel/grossbalatro) | FEASIBLE | Clean texture repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/Desmero/FrenchTarotCavalierCard](https://github.com/Desmero/FrenchTarotCavalierCard) | FEASIBLE | Clean `FrenchTarotCavalierCard.lua` repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/DorkDad141/balatro](https://github.com/DorkDad141/balatro) | FEASIBLE | Clean `RerollPacks.lua` repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/DorkDad141/keyboard-shortcuts](https://github.com/DorkDad141/keyboard-shortcuts) | FEASIBLE | Clean `keyboard_dorkdad.lua` repo; lacks root `.json`/`lovely.toml` |
| [https://github.com/Firch/Bunco](https://github.com/Firch/Bunco) | WAITING | Tree/ref check needed before re-enabling |
| [https://github.com/sabslikesobs/pitywheel](https://github.com/sabslikesobs/pitywheel) | WAITING | Upstream check needed before re-enabling |
| [https://github.com/JensAlamanac/Jens-Almanac](https://github.com/JensAlamanac/Jens-Almanac) | WAITING | Multi-mod collection folder; layout/manifest check pending |
| [https://github.com/Destrokitor/balatro-godmode](https://github.com/Destrokitor/balatro-godmode) | WAITING | Root `Play Balatro with Mods.command` file inspection pending |
| [https://github.com/MathIsFun0/Talisman](https://github.com/MathIsFun0/Talisman) | WAITING | Upstream URL redirect check pending |
| [balatro-multiplayer/balatromultiplayer/](https://github.com/balatro-multiplayer/balatromultiplayer) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [bbbalatromod/bbbalatro/](https://github.com/bbbalatromod/bbbalatro) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [bconlon1/balatrones-modpack-manager/](https://github.com/bconlon1/balatrones-modpack-manager) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [besteon/balatrobot/](https://github.com/besteon/balatrobot) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [blackfan321/balatro-completionist-plus-plus-tracker/](https://github.com/blackfan321/balatro-completionist-plus-plus-tracker) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [blizzowx/balatro---themed-jokers/](https://github.com/blizzowx/balatro---themed-jokers) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [developerrowan/amplifiedscreenshake/](https://github.com/developerrowan/amplifiedscreenshake) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [dps2004/5cebalatro/](https://github.com/dps2004/5cebalatro) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [emperorgesar/balatro-colour-selector/](https://github.com/emperorgesar/balatro-colour-selector) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [encarvlucas/encarvlucasbalatromods/](https://github.com/encarvlucas/encarvlucasbalatromods) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [erachlin/pijoker/](https://github.com/erachlin/pijoker) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [ericthetoon/fortlatro/](https://github.com/ericthetoon/fortlatro) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [flounderlul/dice-seals/](https://github.com/flounderlul/dice-seals) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [fosterbarnes/balatrogaypenis/](https://github.com/fosterbarnes/balatrogaypenis) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [gabepesco/balatroancientjokerfix/](https://github.com/gabepesco/balatroancientjokerfix) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [goldenepsilon/balatro-communitypack/](https://github.com/goldenepsilon/balatro-communitypack) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [goldenepsilon/balatro_collectionfix/](https://github.com/goldenepsilon/balatro_collectionfix) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [goldenepsilon/shampack/](https://github.com/goldenepsilon/shampack) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [goldfighter5/golds-cards/](https://github.com/goldfighter5/golds-cards) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [hellyom/hellyombalatromods/](https://github.com/hellyom/hellyombalatromods) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [heyimkyu/balatro-gay/](https://github.com/heyimkyu/balatro-gay) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [heyimkyu/balatro-slutty-joker/](https://github.com/heyimkyu/balatro-slutty-joker) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [ijohnmaged/multi-jokers/](https://github.com/ijohnmaged/multi-jokers) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [ilikecheese0/cheesyjokers/](https://github.com/ilikecheese0/cheesyjokers) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [infarcactus/balatro-custom-sound-player/](https://github.com/infarcactus/balatro-custom-sound-player) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [itayfeder/codex-arcanum/](https://github.com/itayfeder/codex-arcanum) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [itayfeder/federapi-balatro/](https://github.com/itayfeder/federapi-balatro) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [itayfeder/musicalsuit/](https://github.com/itayfeder/musicalsuit) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [jacobr1227/double_seals/](https://github.com/jacobr1227/double_seals) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [jamesthejellyfish/badapplebalatro/](https://github.com/jamesthejellyfish/badapplebalatro) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [jamesthejellyfish/infinitescoremod/](https://github.com/jamesthejellyfish/infinitescoremod) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [jamesthejellyfish/jellymod/](https://github.com/jamesthejellyfish/jellymod) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [jdbye/balatromods/](https://github.com/jdbye/balatromods) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [jeffvi/dx-tarots/](https://github.com/jeffvi/dx-tarots) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [jenwalter666/jensbalatrocollection/](https://github.com/jenwalter666/jensbalatrocollection) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [jie65535/jmods/](https://github.com/jie65535/jmods) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [jimbostats/jimbo-stats-mod/](https://github.com/jimbostats/jimbo-stats-mod) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [jkd3vld/balatrotagpreview/](https://github.com/jkd3vld/balatrotagpreview) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [jlwoolf/dnasplice/](https://github.com/jlwoolf/dnasplice) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [jonasjoe233/endless-loop-music/](https://github.com/jonasjoe233/endless-loop-music) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [jopstro/balatromods/](https://github.com/jopstro/balatromods) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [juliandeclercq/harambes-chosen/](https://github.com/juliandeclercq/harambes-chosen) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [jumbocarrot0/redux-arcanum/](https://github.com/jumbocarrot0/redux-arcanum) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [ken-shi/balatro_cardbackinjection/](https://github.com/ken-shi/balatro_cardbackinjection) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [ken-shi/balatro_highcardmod/](https://github.com/ken-shi/balatro_highcardmod) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [kjossul/betterstakes/](https://github.com/kjossul/betterstakes) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [kjossul/neowblessings/](https://github.com/kjossul/neowblessings) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [kleinfreund/balatrolator/](https://github.com/kleinfreund/balatrolator) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [lafiosca/greenneedle/](https://github.com/lafiosca/greenneedle) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [lnxfca/balatro-mods/](https://github.com/lnxfca/balatro-mods) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [lunaastracassiopeia/lunasbalatromods/](https://github.com/lunaastracassiopeia/lunasbalatromods) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [lusciousdev/lushmod/](https://github.com/lusciousdev/lushmod) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [luuumine/balaquints/](https://github.com/luuumine/balaquints) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [mathisfun0/immolate/](https://github.com/mathisfun0/immolate) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [mathisfun0/jensbalatrocollection/](https://github.com/mathisfun0/jensbalatrocollection) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [mathisfun0/trance/](https://github.com/mathisfun0/trance) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [mi1ck/jimbos-histories/](https://github.com/mi1ck/jimbos-histories) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [mi1ck/milcks-qol/](https://github.com/mi1ck/milcks-qol) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [mikaschoenmakers/mikasbalatro/](https://github.com/mikaschoenmakers/mikasbalatro) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [miku1958/balatro.antihypertensive/](https://github.com/miku1958/balatro.antihypertensive) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [mojimoon/mojibalatro/](https://github.com/mojimoon/mojibalatro) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [morpline/feedthevampire/](https://github.com/morpline/feedthevampire) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [morpline/morjokers/](https://github.com/morpline/morjokers) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [muddieee/balatro_victory_royale/](https://github.com/muddieee/balatro_victory_royale) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [muddieee/metal_card_falling/](https://github.com/muddieee/metal_card_falling) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [muddieee/sun_is_sus/](https://github.com/muddieee/sun_is_sus) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [mwithington/silverseal/](https://github.com/mwithington/silverseal) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [mysthaps/balatromods/](https://github.com/mysthaps/balatromods) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [newtthefish/sylviesilly/](https://github.com/newtthefish/sylviesilly) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [nicholassam6425/balatro-mods/](https://github.com/nicholassam6425/balatro-mods) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [nitablade/balatro_properrussian/](https://github.com/nitablade/balatro_properrussian) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [notmario/balatrowebsitetemplate/](https://github.com/notmario/balatrowebsitetemplate) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [numbuh214/enhanceapi/](https://github.com/numbuh214/enhanceapi) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [numbuh214/x-card/](https://github.com/numbuh214/x-card) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [olenicandrei/balatro-romanian-translations/](https://github.com/olenicandrei/balatro-romanian-translations) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [optimuspi/balatroseedoracle/](https://github.com/optimuspi/balatroseedoracle) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [optimuspi/ouija/](https://github.com/optimuspi/ouija) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [plagger7/house-of-hearts/](https://github.com/plagger7/house-of-hearts) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [r-metal/balatro-seed-suite/](https://github.com/r-metal/balatro-seed-suite) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [rakibryan/after-five-api/](https://github.com/rakibryan/after-five-api) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [rakibryan/betmma-jokers-mobile-friendly/](https://github.com/rakibryan/betmma-jokers-mobile-friendly) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [rakibryan/hand-of-six-smods/](https://github.com/rakibryan/hand-of-six-smods) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [rakibryan/rule-breaker-joker/](https://github.com/rakibryan/rule-breaker-joker) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [rattlingsnow353/inkandcolor/](https://github.com/rattlingsnow353/inkandcolor) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [redrcknrbn/panley-joker/](https://github.com/redrcknrbn/panley-joker) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [signez/balatro-sprites-i18n/](https://github.com/signez/balatro-sprites-i18n) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [snoresville/balatro-blunt-joker/](https://github.com/snoresville/balatro-blunt-joker) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [snoresville/balatro-double-tag-joker/](https://github.com/snoresville/balatro-double-tag-joker) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [snoresville/balatro-emergence-joker/](https://github.com/snoresville/balatro-emergence-joker) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [snowylight/datealivebalatro/](https://github.com/snowylight/datealivebalatro) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [snowylight/gamespeed-display-and-spacereroll/](https://github.com/snowylight/gamespeed-display-and-spacereroll) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [snowylight/multipack/](https://github.com/snowylight/multipack) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [snowylight/starrailevents/](https://github.com/snowylight/starrailevents) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [snowylight/zilliax/](https://github.com/snowylight/zilliax) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [sparktimus/balatro95/](https://github.com/sparktimus/balatro95) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [spikeof2010/jankjonklers/](https://github.com/spikeof2010/jankjonklers) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [sse2/balatro-ultimate-speedup-mod/](https://github.com/sse2/balatro-ultimate-speedup-mod) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [ssyangchn/manualflip/](https://github.com/ssyangchn/manualflip) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [steamodded/examples/](https://github.com/steamodded/examples) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [system-of-root/roots_balatro_mods/](https://github.com/system-of-root/roots_balatro_mods) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [tacodiva/motely/](https://github.com/tacodiva/motely) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [tgreenmonkey/deck-inversion-challenge-konfiguration/](https://github.com/tgreenmonkey/deck-inversion-challenge-konfiguration) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [tsunamiinfantasy/balatroquickload/](https://github.com/tsunamiinfantasy/balatroquickload) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [tucaonormal/laststand/](https://github.com/tucaonormal/laststand) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [tvroonhove/hanafudahybridmod/](https://github.com/tvroonhove/hanafudahybridmod) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [uppedhealer8521/ogtextures/](https://github.com/uppedhealer8521/ogtextures) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [uppedhealer8521/riff-raffling/](https://github.com/uppedhealer8521/riff-raffling) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [v-rtualized/disableverdantleaf/](https://github.com/v-rtualized/disableverdantleaf) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [wilsonthewolf/balatro-mods/](https://github.com/wilsonthewolf/balatro-mods) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [wilsonthewolf/balatro-save-loader/](https://github.com/wilsonthewolf/balatro-save-loader) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [wiwiweb/balatromods/](https://github.com/wiwiweb/balatromods) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [xenocheart/crimsons-ultimate-card-collection/](https://github.com/xenocheart/crimsons-ultimate-card-collection) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [xioxin/balatromods/](https://github.com/xioxin/balatromods) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [zarenoff/balatro-handpreview-ru/](https://github.com/zarenoff/balatro-handpreview-ru) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [zei33/balatro-safety-balamod/](https://github.com/zei33/balatro-safety-balamod) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [zei33/deselect-all-balamod/](https://github.com/zei33/deselect-all-balamod) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
| [zjwcy/balatro_big_bang_by_zjwcy/](https://github.com/zjwcy/balatro_big_bang_by_zjwcy) | UNVERIFIED | Extracted from awesome-balatro README; live tree/manifest inspection pending |
