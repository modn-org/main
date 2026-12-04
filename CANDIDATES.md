# Balatro Repository Candidates & Audit Status

Status values used across discovery passes (`2026-12-04`):
- **APPROVED**: Inspected live on GitHub, active, regular-file-only tree, no prohibited executable/save payloads, valid root `lovely.toml` or Steamodded/Lovely manifest, and included in `mods/balatro/*.json` on branch `balatro/add-community-mods`.
- **FEASIBLE**: Clean repository structure/metadata verified, suitable for a later bucket batch once dependencies or release-cycle prerequisites are ready.
- **BLOCKED**: Blocked by a known technical/contract constraint (e.g., `.ps1` build/release scripts blocked by `EXECUTABLE_PAYLOAD` pending issue #294, Git submodules `160000` / non-regular entries, or uncataloged external dependencies).
- **REJECTED**: Archived repository, prohibited binary/script payload without a safe path, or non-mod/data-only JSON without a supported `lovely.toml` or mod manifest.
- **WAITING**: Held back from immediate push due to an environment URL filter or pending upstream/release check.
- **UNVERIFIED**: Mentioned in search/notes without a completed live tree/manifest inspection in this pass.

| Upstream Repo | Status | Notes |
| --- | --- | --- |
| `nh6574/JokerDisplay` | APPROVED | `joker-display` (`2.0.9`) @ `6fc0fcaa4768ad2b1fb8c3acfed6268182a06e8c` |
| `SleepyG11/HandyBalatro` | APPROVED | `handy` (`2.0.8`) @ `3febfc63056062269ded8648273d6cc4987c19f7` |
| `larswijn/CardSleeves` | APPROVED | `card-sleeves` (`1.9.4`) @ `f655dfc5687c84592dcd558b49e2bd06a61a74eb` |
| `OceanRamen/Saturn` | APPROVED | `saturn` (`0.2.2-E-ALPHA`) @ `f74be8305d871af5ecd3467ab6c88591732d8919` |
| `WilsontheWolf/DebugPlus` | APPROVED | `debug-plus` (`1.6.0~dev`) @ `77e494b68126ef77a2f3c6cea8f025fc577004f9` |
| `notmario/MoreFluff` | APPROVED | `more-fluff` (`1.9.99999`) @ `7743a258c2e9397f11ee54e09499e7d749b1f79f` |
| `SDM0/SDM_0-s-Stuff` | APPROVED | `sdm0s-stuff` (`1.7.3a`) @ `3a0e52b671c71911bfd8780a21450db0a94f9b72` |
| `crmykybord/Sculio` | APPROVED | `sculio` (`1.7.7`) @ `726891eb7289a3af84c47c82dc0c210efe062afe` |
| `Agoraaa/FlushHotkeys` | APPROVED | `flush-hotkeys` (`1.0.7`) @ `2f0a91f31a68934fa4784d4718aa4a5afc583c83` |
| `Fantom-Balatro/Fantoms-Preview` | APPROVED | `fantoms-preview` (`2.5.0`) @ `ade1c0d89b80133ca8c569e948fb86c149296c4c` |
| `SomeCoder99/balatro-plus` | APPROVED | `balatro-plus` (`1.0.2-a`) @ `6ebf7156012481242adc0d9e12537dcf387173f1` |
| `SirMaiquis/Balatro-Stickers-Always-Shown` | APPROVED | `stickers-always-shown` (`1.4.0`) @ `8bc6d74796aee5e78e817591ea42575099519964` |
| `Aurelius7309/SixSuits` | APPROVED | `six-suits` (`1.2.1`) @ `d2044ee3590d7598cc9e4df6739aa8e3ee4b1258` |
| `SDM0/Joker-Evolution` | APPROVED | `joker-evolution` (`1.2.3d`) @ `0522c57ad6db4de383e1bfc838c5fad0a2acd46b` |
| `thaeta-of-diamonds/Balatro-Draft` | APPROVED | `balatro-draft` (`1.0.0dev`) @ `7ae347d055380132ae42a926d6bd8ef0a4abb364` |
| `Breezebuilder/DismissAlert` | APPROVED | `dismiss-alert` (`1.0.0`) @ `391f0d848d8d2ae8739c55d239fa0125b222338b` |
| `Balatro-Multiplayer/BalatroMultiplayerAPI` | APPROVED | `balatro-multiplayer-api` (`1.0.8`) @ `8e106e2feb33d2fd8817a7fe9b0d9f058e9b3500` |
| `Balatro-Multiplayer/BalatroMultiplayerPvP` | APPROVED | `balatro-multiplayer-pvp` (`1.0.8`) @ `9e54f17178ceea7ec7bf5d96e11d70a8a4f0a8f2` |
| `Eremel/Malverk` | APPROVED | `malverk` (`1.1.5`) @ `6eebce050a591e80bc4962f30d200a718ac68943` (enabled after `module.lua` `0.4.0` `settings*` fix) |
| `stupxd/Cartomancer` | APPROVED | `cartomancer` (`4.17.9`) @ `f328d4684c9e404062cff840b7a8b5e815a61e1f` |
| `stupxd/Blueprint` | APPROVED | `blueprint` (`3.3.3`) @ `0d900d8bde09f8685f1e0df823a243bf122f8ea8` |
| `OceanRamen/Brainstorm` | APPROVED | `brainstorm` (`1.1.0-alpha`) @ `9a8fd6a0b9db081087c3359f7fdb9326e58503f9` |
| `Breezebuilder/SystemClock` | APPROVED | `system-clock` (`1.7.1`) @ `be74324220b42f066309dbb9edbbfd45453435d7` |
| `kasimeka/balatro-typist-mod` | APPROVED | `typist` (`2.3.0`) @ `5aff78725b1e27c0c9c3233e331ff44bc2af0a78` |
| `eramdam/sticky-fingers` | APPROVED | `sticky-fingers` (`1.4.1`) @ `4a73d330ccf6c1684d63292148db2745eaf368a6` |
| `ohpahn/opandoras-box` | APPROVED | `opandoras-box` (`1.0.0`) @ `290101d2b62d7d24b0cb85abb9ac411bb88ec66f` |
| `OppositeWolf770/JokerSellValue` | APPROVED | `joker-sell-value` (`1.3.0`) @ `418806fc7554c20ed29266a991e96e3be483a861` |
| `wingedcatgirl/SpectrumFramework` | APPROVED | `spectrum-framework` (`1.0.0~BETA-20250904`) @ `ad536b5e738daaa555bca899377aef183924924b` |
| `wingedcatgirl/re-Unlock-All` | APPROVED | `re-unlock-all` (`1.1.2`) @ `3d7a193197a16d3a9dd075dd18bd1c53afc0726b` |
| `milankapitein/milatro-mod` | APPROVED | `milatro` (`1.1.0`) @ `388996717a45404d0078eaa8ff6345d220dd5d20` |
| `wingedcatgirl/Menthol` | APPROVED | `menthol` (`1.0.1~BETA-20260802`) @ `84df1e43cb44eefc8c57c0efae120e2580e6d487` |
| `antler5/Balatro-Planet-Card-Cash-Out-Mod` | APPROVED | `planet-card-cash-out` (`1.0.0`) @ `06072e2e36eeaa2a4213c3cbcfbf2f31c5032436` |
| `ErikDombi/Cardsharp` | APPROVED | `cardsharp` (`1.0.1`) @ `7f824f02a9bf34846906de968ac59612d4eb7bec` |
| `mysteryAftermath/dealers-choice` | APPROVED | `dealers-choice` (`1.1.0`) @ `f26ae58aa5968e6c930dbebbaa3fb760b0f6a9fe` |
| `wingedcatgirl/Go-To-Bed--Minty` | APPROVED | `go-to-bed-minty` (`1.1.1`) @ `3899f54f00c67a8ffd4191cd3bb07b1ecacc2ac4` |
| `RenSnek/PlanetX` | APPROVED | `planet-x` (`0.1.0`) @ `1e513574e1625bbdc96beff4b738c17d600552aa` |
| `jagodben/Balatro-Record-Stats-Mod` | APPROVED | `balatro-stats` (`0.3.0`) @ `3823684318cf1774e798c6248e98da88b3530b7c` |
| `RakibRyan/simple-fps-display-balatro` | APPROVED | `simple-fps-display` (`1.0.0`) @ `245cb8408918bb12fb8c48b032a7c3c5fd38d2ab` |
| `ErikDombi/Foresight` | APPROVED | `foresight` (`1.0.0`) @ `31dabff7deb939c79db92eb054006da01d5d5507` |
| `BaconRollz14/balatro-shop-curator` | APPROVED | `shop-curator` (`1.2.0`) @ `7a0ce3df12538ad46ab68cd7cb9945ac0282e4df` |
| `overajhe92e/isos-hellishlandfill` | APPROVED | `faint-disarray` (`0.0.0-redo`) @ `88d78841096b6c3517777ef4df28e2cf8aedbb48` |
| `wingedcatgirl/re-Blue-Stake` | APPROVED | `re-blue-stake` (`0.2.1`) @ `96b52f714219c6a90298b59ac00b2631ac6be7a4` |
| `CrazyCat911/Badlatro` | APPROVED | `badlatro` (`0.0.1~ALPHA`) @ `d46ef89dbebc58c6b68c6b54b2e1659245d94933` |
| `Gahxzafe/I-wanna-be-the-balatroman` | APPROVED | `balatroman` (`0`) @ `6befea90e3c6620007dfae58eeca0de9dfba2930` |
| `andy-balatro/Left-Tags` | APPROVED | `left-tags` (`1.2.1`) @ `2a596f7e9d5e603d9aa44fb18679eaa463f51692` |
| `msf1zz/plusjoker` | APPROVED | `plus-joker` (`1.0.0`) @ `564f4d4f1005e7821628e0974261a3333ad4a866` |
| `adambennett/balatro-deckcreator` | APPROVED | `deck-creator` (`1.2.2`) @ `676f4d4a47d743e572413eb50dad63febacd93c9` |
| `AkitaAttribute/IncreaseJokerCap` | APPROVED | `increase-joker-cap` (`1.0.0`) @ `156cb0776663e8dce45531e2210551384ba27eb5` |
| `AkitaAttribute/IncreaseSoulProbability` | APPROVED | `increase-soul-probability` (`1.0.0`) @ `c8c257de1b710f8d96cb0654650390b12fed4d51` |
| `acetna/quilombo` | APPROVED | `quilombo` (`1.0.0`) @ `ecc98db6a6ba901e80e2280aa21322f647ee047f` |
| `AlexyoTheFirst/Lynverse-Jokers` | APPROVED | `lynverse-jokers` (`2.0.0`) @ `7fb73bca58f5fbbf5a8e97a813aa28f42e288305` |
| `Bazinga9000/MathBlinds` | APPROVED | `math-blinds` (`1.0.0`) @ `8807e864055b5f1c2f8e5c99c3b0dbde68d7bef8` |
| `Aurelius7309/Survival` | APPROVED | `survival` (`1.0.0`) @ `cb3b78cb347111b148646c81f82d72b0a13a45c7` |
| `GauntletGames-2086/D6-Jokers` | APPROVED | `d6-jokers` (`0.7.22`) @ `ac2a2ae675aa81525fefefb7d07136b307f7aa9b` |
| `dvrp0/distro` | APPROVED | `distro` (`1.0.0`) @ `ecfb89c04be88f43633b88f3ee9f24c50bc7e510` |
| `Eremel/SpectralRecolours` | APPROVED | `spectral-recolours` (`1.0.0`) @ `e3f6a4d1e008118d32fc570b9796f7c4018a1557` |
| `Mysthaps/LobotomyCorp` | BLOCKED | Declares uncataloged dependency `blindexpander` |
| `wingedcatgirl/Bibliography` | BLOCKED | Declares uncataloged dependency `Amulet` |
| `DivvyCr/Balatro-Preview` | BLOCKED | Git submodule (`160000`) -> `GIT_SOURCE_UNSUPPORTED_ENTRY` |
| `DivvyCr/Balatro-History` | BLOCKED | Git submodule (`160000`) -> `GIT_SOURCE_UNSUPPORTED_ENTRY` |
| `dps2004/super-balatrio-bros` | BLOCKED | Git submodule (`160000`) -> `GIT_SOURCE_UNSUPPORTED_ENTRY` |
| `alex-cova/perkeoapp` | BLOCKED | Non-regular entries (`120000`) -> `GIT_SOURCE_UNSUPPORTED_ENTRY` |
| `SirMaiquis/Balatro-FinalBoss` | BLOCKED | Root `create_release.ps1` (`EXECUTABLE_PAYLOAD`, tracked in `modn-org/modn#294`) |
| `HuyTheKiller/SilkTouch` | BLOCKED | Root `make_release.ps1` (`EXECUTABLE_PAYLOAD`, tracked in `modn-org/modn#294`) |
| `JCMexplains/balatro-best-hand` | BLOCKED | Root `release.ps1` (`EXECUTABLE_PAYLOAD`, tracked in `modn-org/modn#294`) |
| `SirMaiquis/Balatro-TagManager` | BLOCKED | Root `create_release.ps1` (`EXECUTABLE_PAYLOAD`, tracked in `modn-org/modn#294`) |
| `SirMaiquis/Balatro-Baldatro` | BLOCKED | Root `create_release.ps1` (`EXECUTABLE_PAYLOAD`, tracked in `modn-org/modn#294`) |
| `Flounderlul/FloundersJokers` | BLOCKED | `.ps1` build scripts under `tools/` (`EXECUTABLE_PAYLOAD`, tracked in `modn-org/modn#294`) |
| `BurntToasters/balatro-save-editor-gui` | BLOCKED | `.ps1` build scripts (`EXECUTABLE_PAYLOAD`) & save editor tool |
| `bladeSk/readabletro` | REJECTED | Executable payloads (`.cmd`, `.dll`, `.exe`) |
| `FunctionalNyx/Horizon` | REJECTED | `assets/pa75bPr.bat` (`EXECUTABLE_PAYLOAD`) |
| `3XPLwastaken/naneINF-Balatro-Modloader` | REJECTED | `ssl.dll` (`EXECUTABLE_PAYLOAD`) & mobile loader |
| `alex-cova/balatro4j` | REJECTED | `gradlew.bat` (`EXECUTABLE_PAYLOAD`) & Java seed searcher tool |
| `blake502/balatro-mobile-maker` | REJECTED | `publish.bat` (`EXECUTABLE_PAYLOAD`) & mobile packager tool |
| `Dimserene/Balatro-ModpackManager` | REJECTED | `.exe`/`.dll` binaries (`EXECUTABLE_PAYLOAD`) |
| `FrBmt-BIGetNouf/balatro-french-translations` | REJECTED | `Better_FR_Windows.cmd` (`EXECUTABLE_PAYLOAD`) |
| `AkitaAttribute/ReplaceJokers` | REJECTED | Root `jokers.json` contains card definitions rather than mod manifest |
| `Ch3rryC0d3r/JokerDeck` | REJECTED | Root `ver.json` contains version only (no mod `id`/`main_file`) |
| `SpectralPack/Talisman` | REJECTED | Archived repository |
| `AlexDavies8/balatro-mods` | REJECTED | Archived repository |
| `AutumnMood924/AutumnMoodMechanics` | REJECTED | Archived repository |
| `AutumnMood924/TheAutumnCircus` | REJECTED | Archived repository |
| `Toeler/Balatro-HandPreview` | FEASIBLE | Clean Lua/lovely repo; lacks root `.json`/`lovely.toml` |
| `Kooluve/Better-Mouse-And-Gamepad` | FEASIBLE | Clean Lua/lovely repo; lacks root `.json`/`lovely.toml` |
| `JupiterianSoul/Balatro-Overhaul` | FEASIBLE | Active online mod repo; lacks root `.json`/`lovely.toml` |
| `Zei33/balatro-safety-steamodded` | FEASIBLE | Clean Steamodded mod; lacks root `.json`/`lovely.toml` |
| `Zei33/deselect-all-steamodded` | FEASIBLE | Clean Steamodded mod; lacks root `.json`/`lovely.toml` |
| `happinyz/BalatroFoldButton` | FEASIBLE | Clean Lua mod; lacks root `.json`/`lovely.toml` |
| `NataKilar/Balatro-Wilds` | FEASIBLE | Clean texture pack; lacks root `.json`/`lovely.toml` |
| `Kastamera/SlayThePrincess` | FEASIBLE | Clean content mod; lacks root `.json`/`lovely.toml` |
| `William-Z14/cursed-gifts-balatro` | FEASIBLE | Active content mod; lacks root `.json`/`lovely.toml` |
| `jacksoncmu/smallworld-deck-balatro` | FEASIBLE | Clean deck mod; lacks root `.json`/`lovely.toml` |
| `PixeledLobster/Quick-Hand-Selector` | FEASIBLE | Clean Lua mod; lacks root `.json`/`lovely.toml` |
| `PixeledLobster/balatro-alternative-speed-toggle` | FEASIBLE | Clean Lua mod; lacks root `.json`/`lovely.toml` |
| `RakibRyan/always-show-seed-rekindled-balatro` | FEASIBLE | Clean Lua mod; lacks root `.json`/`lovely.toml` |
| `RakibRyan/exit-button-rekindled-balatro` | FEASIBLE | Clean Lua mod; lacks root `.json`/`lovely.toml` |
| `Sciman101/AllJokersChallenge` | FEASIBLE | Clean repo (`README.md`); lacks root `.json`/`lovely.toml` |
| `CeruleanKay/sharpcards` | FEASIBLE | Clean texture repo; lacks root `.json`/`lovely.toml` |
| `svrnm/balatro-otel` | FEASIBLE | Clean telemetry/mod repo; lacks root `.json`/`lovely.toml` |
| `ayla6/balatro-traducao-pt-br` | FEASIBLE | Clean PT-BR translation; lacks root `.json`/`lovely.toml` |
| `AbhinavR314/BalatroOlympus` | FEASIBLE | Clean `olympus.lua` repo; lacks root `.json`/`lovely.toml` |
| `AiksiLotl/Pauper-Deck` | FEASIBLE | Clean `PauperDeck.lua` repo; lacks root `.json`/`lovely.toml` |
| `aleksxar/EclipseTextures` | FEASIBLE | Clean `EclipseTextures.lua` repo; lacks root `.json`/`lovely.toml` |
| `alexse13dev/balatro-texture-packs` | FEASIBLE | Clean texture repo; lacks root `.json`/`lovely.toml` |
| `AlexZGreat/Ro-Balatro` | FEASIBLE | Clean `Ro-Balatro.lua` repo; lacks root `.json`/`lovely.toml` |
| `Amvoled/Masquerade` | FEASIBLE | Clean `Masquerade.lua` repo; lacks root `.json`/`lovely.toml` |
| `Amvoled/Taikomochi` | FEASIBLE | Clean `Taikomochi.lua` repo; lacks root `.json`/`lovely.toml` |
| `ao-u/ror2funnyitems` | FEASIBLE | Clean Lua mod; lacks root `.json`/`lovely.toml` |
| `Ard1tion/Improved-Booster-Tarots` | FEASIBLE | Clean repo; lacks root `.json`/`lovely.toml` |
| `ascriptmaster/Balatro-Nihility` | FEASIBLE | Clean Lua mod; lacks root `.json`/`lovely.toml` |
| `Aurelius7309/StylishSleeves` | FEASIBLE | Clean `StylishSleeves.lua` repo; lacks root `.json`/`lovely.toml` |
| `AxBolduc/GreenSeal` | FEASIBLE | Clean `GreenSeal.lua` repo; lacks root `.json`/`lovely.toml` |
| `balamod/balamod` | FEASIBLE | Balamod loader/repo; lacks root `.json`/`lovely.toml` |
| `betmma/my_balatro_mods` | FEASIBLE | Multi-submod repo; lacks root `.json`/`lovely.toml` |
| `bryanthaboi/solatro` | FEASIBLE | Clean repo; lacks root `.json`/`lovely.toml` |
| `cantlookback/balatrOverlay` | FEASIBLE | Clean `balatroverlay.lua` repo; lacks root `.json`/`lovely.toml` |
| `CarrotonMan/balatrodarkmode` | FEASIBLE | Clean texture repo; lacks root `.json`/`lovely.toml` |
| `ChrisHanel/grossbalatro` | FEASIBLE | Clean texture repo; lacks root `.json`/`lovely.toml` |
| `Desmero/FrenchTarotCavalierCard` | FEASIBLE | Clean `FrenchTarotCavalierCard.lua` repo; lacks root `.json`/`lovely.toml` |
| `DorkDad141/balatro` | FEASIBLE | Clean `RerollPacks.lua` repo; lacks root `.json`/`lovely.toml` |
| `DorkDad141/keyboard-shortcuts` | FEASIBLE | Clean `keyboard_dorkdad.lua` repo; lacks root `.json`/`lovely.toml` |
| `Firch/Bunco` | WAITING | Tree/ref check needed before re-enabling |
| `sabslikesobs/pitywheel` | WAITING | Upstream check needed before re-enabling |
| `JensAlamanac/Jens-Almanac` | WAITING | Multi-mod collection folder; layout/manifest check pending |
| `Destrokitor/balatro-godmode` | WAITING | Root `Play Balatro with Mods.command` file inspection pending |
| `MathIsFun0/Talisman` | WAITING | Upstream URL redirect check pending |
| `nh6574/VanillaRemade` | UNVERIFIED | Mentioned in search; live tree/manifest inspection pending |
| `nh6574/JoyousSpring` | UNVERIFIED | Mentioned in search; live tree/manifest inspection pending |
| `uptudev/bmag` | UNVERIFIED | Mentioned in search; live tree/manifest inspection pending |
| `skyline69/balatro-mod-index` | UNVERIFIED | Mentioned in search; live tree/manifest inspection pending |
| `blake502/balatro-mobile-maker` | UNVERIFIED | Also listed as non-mod tool in search notes |
| `BurntToasters/balatro-save-editor-gui` | UNVERIFIED | Also listed as non-mod tool in search notes |
| `OptimusPi/BalatroSeedOracle` | UNVERIFIED | Seed searcher tool; live tree inspection pending |
| `MathIsFun0/Immolate` | UNVERIFIED | OpenCL seed searcher tool; live tree inspection pending |
| `tacodiva/Motely` | UNVERIFIED | C# SIMD seed searcher tool; live tree inspection pending |
| `Arcadi4/balatro-agent` | UNVERIFIED | MCP/CLI agent tool; live tree inspection pending |
| `namecallfilter/antezero` | UNVERIFIED | RL bot/simulator repo; live tree inspection pending |
| `polina4096/Ballad` | UNVERIFIED | LLM play repo; live tree inspection pending |
| `Anto640/balatro-engine-sim` | UNVERIFIED | Decision-assistant/sim repo; live tree inspection pending |
| `jasperwang614/balatro-mod-manager` | UNVERIFIED | Android mod manager app; live tree inspection pending |
| `tobfd/balatro-save-sync` | UNVERIFIED | Save sync tool; live tree inspection pending |
| `MrDiamondDog/balatrools` | UNVERIFIED | Tools/resources repo; live tree inspection pending |
| `LnxFCA/balatro-menv` | UNVERIFIED | Mod dev env repo; live tree inspection pending |
