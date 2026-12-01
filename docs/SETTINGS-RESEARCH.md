# DAF Browser — Settings Research

**Purpose:** a categorized inventory of settings DAF Browser should offer over
time, so the browser keeps improving after every release. Built by comparing
the settings of the three desktop browsers DAF is measured against.

**Researched:** 1 December 2026
**Browsers checked:**
- Google Chrome **159** stable (25 Nov 2026; 158.0.8127.88/.89, 23 Nov 2026,
  was the critical CVE-2026-134401 fix build)
- Brave **1.100.58** desktop (18 Nov 2026; on Chromium 156–159 track;
  1.98 was on Chromium 156, 1.97.57 on Chromium 155)
- Firefox **161** (24 Nov 2026; 162 scheduled 8 Dec 2026). Firefox redesigned
  its Settings layout in June 2026 into new panels (Account and sync, Home
  and startup, Search, Privacy and security, Passwords and autofill,
  Appearance, Downloads, Tabs and browsing, Accessibility, Languages,
  AI Controls, Permissions and data, Firefox Labs, About Firefox).

**How to read the tables:**
- **C / B / F** = Chrome / Brave / Firefox. `✓` = has the setting,
  `~` = partial or via extension, `—` = does not have it.
- **Chromium pref** = the preference key in the profile `Preferences` file,
  given only where it could be established from Chromium source
  (`chrome/common/pref_names.cc`/`.h`, checked Dec 2026) or a documented
  source. Where the key could not be confirmed it says **verify** — check it
  in the Chromium source before wiring the setting to it.
  Content-setting values are integers: 1 = allow, 2 = block, 3 = ask,
  4 = session only.
- **Firefox pref** = the `about:config` key, given where established.
- **Phase:** **1** = first release (v1.0) · **2** = next releases ·
  **Later** = after v1, when the base is stable. Phase 1 means: the setting
  exists in the UI and works; inherited Chromium defaults count only if they
  are surfaced or deliberately set.
- All wording below is paraphrased in DAF's own words. No other browser's UI
  text, branding, icons or code is copied here.

---

## 1. Privacy & security

| # | Setting | C | B | F | Chromium pref / Firefox pref | Phase |
|---|---|---|---|---|---|---|
| 1.1 | Native ad & tracker blocking, on by default | — | ✓ | ~ | DAF-only: `daf.guard.*` (new) / — | 1 |
| 1.2 | Blocking strength: Standard / Strict | — | ✓ | ✓ | DAF-only / `browser.contentblocking.category` | 1 |
| 1.3 | Per-site blocking switch in the address-bar panel | — | ✓ | ✓ | DAF-only / — | 1 |
| 1.4 | Fingerprint protection (randomise identifying values) | — | ✓ | ~ | DAF-only / `privacy.resistFingerprinting` (about:config) | 2 |
| 1.5 | Filter-list manager (built-in + regional + custom lists/rules) | — | ✓ | ~ | DAF-only / — | 2 |
| 1.6 | Per-site script blocking | — | ✓ | ~ | DAF-only / — | Later |
| 1.7 | Block third-party cookies | ✓ | ✓ | ✓ | `profile.cookie_controls_mode` / `network.cookie.cookieBehavior` | 1 |
| 1.8 | Block all cookies | ✓ | ✓ | ✓ | `profile.default_content_setting_values.cookies` / `network.cookie.cookieBehavior` | 1 |
| 1.9 | Delete cookies / site data when the browser closes | ✓ | ✓ | ✓ | verify / `privacy.clearOnShutdown.cookies` | 2 |
| 1.10 | View and delete cookies & site data per site | ✓ | ✓ | ✓ | (inherited UI) / — | 1 |
| 1.11 | Safe Browsing, Standard level | ✓ | ✓ | ✓ | `safebrowsing.enabled` / `browser.safebrowsing.malware.enabled`, `browser.safebrowsing.phishing.enabled` | 1 |
| 1.12 | Safe Browsing, Enhanced level (real-time checks, sends more data) | ✓ | ✓ | — | `safebrowsing.enhanced` / — | 2 |
| 1.13 | HTTPS-only mode ("always use secure connections") | ✓ | ✓ | ✓ | `https_only_mode_enabled` / `dom.security.https_only_mode` | 1 |
| 1.14 | Secure DNS (DNS over HTTPS), provider choice | ✓ | ✓ | ✓ | `dns_over_https.mode`, `dns_over_https.templates` / `network.trr.mode` | 2 |
| 1.15 | "Do Not Track" request header | ✓ | ✓ | ✓ | `enable_do_not_track` / `privacy.donottrackheader.enabled` | 2 |
| 1.16 | Site permission: location | ✓ | ✓ | ✓ | `profile.default_content_setting_values.geolocation` / — | 1 |
| 1.17 | Site permission: camera | ✓ | ✓ | ✓ | `profile.default_content_setting_values.media_stream_camera` / — | 1 |
| 1.18 | Site permission: microphone | ✓ | ✓ | ✓ | `profile.default_content_setting_values.media_stream_mic` / — | 1 |
| 1.19 | Site permission: notifications | ✓ | ✓ | ✓ | `profile.default_content_setting_values.notifications` / — | 1 |
| 1.20 | Site permission: pop-ups and redirects | ✓ | ✓ | ✓ | `profile.default_content_setting_values.popups` / — | 1 |
| 1.21 | Site permissions: automatic downloads, MIDI, USB, serial, Bluetooth, HID | ✓ | ✓ | ~ | `profile.default_content_setting_values.automatic_downloads` (+ per-type keys) / — | 2 |
| 1.22 | Site permissions: clipboard, sensors, payment handlers, window placement | ✓ | ✓ | ~ | `profile.default_content_setting_values.*` (per type) / — | 2 |
| 1.23 | WebRTC IP handling (leak protection) | — | ✓ | ✓ | DAF-only / `media.peerconnection.ice.*` | 2 |
| 1.24 | One-click safety check (updates, passwords, harmful extensions) | ✓ | ~ | — | (inherited UI) / — | 2 |
| 1.25 | Delete browsing data (history, cache, downloads, passwords) + on-exit rules | ✓ | ✓ | ✓ | (inherited UI) / `privacy.clearOnShutdown.*` | 1 |
| 1.26 | Auto-remove permissions from sites not visited in a while | ✓ | ✓ | — | verify / — | 2 |
| 1.27 | Private window (no history saved on device) | ✓ | ✓ | ✓ | (inherited) / `browser.privatebrowsing.autostart` | 1 |
| 1.28 | Containers (separate cookie/storage jars per container) | — | ✓ | ~ | DAF-only / extension | Later |
| 1.29 | Tor private window | — | ✓ | — | — / — | Later |

Notes:
- Chrome has no native ad blocker; ad blocking there needs an extension.
  Firefox blocks trackers (Enhanced Tracking Protection) but not ads.
  DAF Guard is DAF's answer to Brave's built-in blocker — same idea, DAF's
  own name, code and design (never reuse the competitor's name or icon).
- 1.12 Enhanced Safe Browsing sends URL data to Google for checks. DAF must
  decide deliberately whether to offer it (default: Standard, see §14).
- 1.28 Containers arrived in Brave 1.92 (July 2026). Firefox offers them
  through an extension. Useful for work/personal accounts on one site.

## 2. Appearance

| # | Setting | C | B | F | Chromium pref / Firefox pref | Phase |
|---|---|---|---|---|---|---|
| 2.1 | Theme: Light / Dark / System default (Light is DAF default) | ✓ | ✓ | ✓ | verify / `browser.theme.*`, `layout.css.prefers-color-scheme.content-override` | 1 |
| 2.2 | Custom colour / theme picker | ✓ | ✓ | ✓ | verify / — | 2 |
| 2.3 | Show / hide Home button + home page address | ✓ | ✓ | ✓ | `browser.show_home_button`, `homepage` / `browser.startup.homepage` | 1 |
| 2.4 | Show / hide bookmarks bar (always, on new tab only, never) | ✓ | ✓ | ✓ | `bookmark_bar.show_on_all_tabs` / `browser.toolbars.bookmarks.visibility` | 1 |
| 2.5 | Toolbar button visibility (pick which buttons show) | ✓ | ✓ | ✓ | verify / — | 2 |
| 2.6 | Sidebar (bookmarks, history, reading list) show / hide | ✓ | ✓ | ✓ | verify / `sidebar.verticalTabs`, `sidebar.revamp` | 2 |
| 2.7 | Font size and minimum font size | ✓ | ✓ | ✓ | `webkit.webprefs.default_font_size`, `webkit.webprefs.default_fixed_font_size` / `font.size.variable.x-western` | 1 |
| 2.8 | Font family choice (standard, serif, sans-serif, monospace) | ✓ | ✓ | ✓ | `webkit.webprefs.fonts.*` / `font.name.*.x-western` | 2 |
| 2.9 | Page zoom (default zoom level, per-site zoom, text-only zoom) | ✓ | ✓ | ✓ | `webkit.webprefs.default_fixed_font_size` (see 2.7); per-site zoom stored per host / `browser.zoom.siteSpecific` | 1 |
| 2.10 | New-tab page layout (background, shortcuts, cards on/off) | ✓ | ✓ | ✓ | DAF-only (dashboard) / `browser.newtabpage.enabled` | 1 |
| 2.11 | Tab shape / density (compact vs comfortable) | ~ | ✓ | ✓ | verify / `browser.uidensity` | 2 |
| 2.12 | Address-bar suggestions sources (history, bookmarks, top sites) | ✓ | ✓ | ✓ | `search.suggest_enabled` / `browser.urlbar.suggest.*` | 2 |

## 3. Default browser & search

| # | Setting | C | B | F | Chromium pref / Firefox pref | Phase |
|---|---|---|---|---|---|---|
| 3.1 | Make DAF the default browser (OS-level button + status) | ✓ | ✓ | ✓ | (OS, no pref) / (OS, no pref) | 1 |
| 3.2 | Default search engine choice (Google, DuckDuckGo, Bing, Brave Search, custom) | ✓ | ✓ | ✓ | `default_search_provider.name`, `.keyword`, `.search_url`, `.suggest_url` / `browser.search.defaultenginename` | 1 |
| 3.3 | Manage search engines (add / edit / remove, keyword shortcuts) | ✓ | ✓ | ✓ | `default_search_provider.*` / `browser.search.*` | 1 |
| 3.4 | Search suggestions in the address bar on/off | ✓ | ✓ | ✓ | `search.suggest_enabled` / `browser.urlbar.suggest.searches` | 1 |
| 3.5 | Search in a private window with a different engine | — | ✓ | ✓ | — / `browser.search.separatePrivateDefault` | Later |
| 3.6 | Search from the DAF Dashboard pill (opens results in a new tab) | — | — | — | DAF-only | 1 |
| 3.7 | Import bookmarks, passwords and settings from another browser | ✓ | ✓ | ✓ | (importer, no pref) / (importer, no pref) | 1 |
| 3.8 | Set the search region / locale | ✓ | ✓ | ✓ | `default_search_provider.*` / `browser.search.region` | 2 |

Notes:
- DAF has no search deal at launch, so the default engine is a product
  decision, not a revenue decision. Keep the choice visible and easy to
  change; never lock it.

## 4. Extensions

| # | Setting | C | B | F | Chromium pref / Firefox pref | Phase |
|---|---|---|---|---|---|---|
| 4.1 | Install extensions from the Chrome Web Store (Manifest V3) | ✓ | ✓ | — | (inherited) / — | 1 |
| 4.2 | Extensions page: enable / disable / remove / details | ✓ | ✓ | ✓ | (inherited) / — | 1 |
| 4.3 | Extension toolbar button + pin / unpin extensions | ✓ | ✓ | ✓ | (inherited) / — | 1 |
| 4.4 | Per-extension site access (all sites, on click, specific sites) | ✓ | ✓ | ✓ | (inherited) / — | 1 |
| 4.5 | Allow extensions in private windows | ✓ | ✓ | ✓ | (inherited) / — | 2 |
| 4.6 | Developer mode (load unpacked, pack extension) | ✓ | ✓ | ✓ | (inherited) / — | 1 |
| 4.7 | Pre-bundled DAF extensions: DAF Urdu + Full Page Fetch | — | — | — | DAF-only / — | 1 |
| 4.8 | Extension keyboard shortcuts | ✓ | ✓ | ✓ | (inherited) / — | 2 |

Notes:
- Manifest V2 is gone from the Chrome Web Store (removed 31 Aug 2026);
  MV3 is the only platform. DAF's bundled extensions must be MV3.
- Firefox uses its own add-on store and format; DAF (Chromium) cannot use it.

## 5. Downloads

| # | Setting | C | B | F | Chromium pref / Firefox pref | Phase |
|---|---|---|---|---|---|---|
| 5.1 | Download location (folder picker) | ✓ | ✓ | ✓ | `download.default_directory` / `browser.download.dir`, `browser.download.folderList` | 1 |
| 5.2 | Ask where to save each file before downloading | ✓ | ✓ | ✓ | `download.prompt_for_download` / `browser.download.useDownloadDir` | 1 |
| 5.3 | Downloads page (list, search, open folder, clear list) | ✓ | ✓ | ✓ | (inherited) / — | 1 |
| 5.4 | Download bubble / toolbar button behaviour | ✓ | ✓ | ✓ | `download_bubble.partial_view_enabled` / — | 2 |
| 5.5 | Block dangerous downloads / warn on suspicious files | ✓ | ✓ | ✓ | `download_restrictions` / `browser.safebrowsing.downloads.enabled` | 1 |
| 5.6 | Auto-open certain file types after download | ✓ | ✓ | ✓ | (per-type handler) / `browser.download.*` + Applications | 2 |
| 5.7 | Show download speed / progress in toolbar | ✓ | ✓ | ✓ | (inherited) / — | 2 |

## 6. Tabs & windows

| # | Setting | C | B | F | Chromium pref / Firefox pref | Phase |
|---|---|---|---|---|---|---|
| 6.1 | Startup: open new tab / restore last session / open specific pages | ✓ | ✓ | ✓ | `session.restore_on_startup`, `session.urls_to_restore_on_startup` / `browser.startup.page` | 1 |
| 6.2 | Tab groups (name, colour, collapse, save group) | ✓ | ✓ | ✓ | (inherited) / `browser.tabs.groups.enabled` (verify) | 2 |
| 6.3 | Vertical tabs | — | ✓ | ✓ | DAF-only / `sidebar.verticalTabs` | Later |
| 6.4 | Tab search (find an open tab by title/URL) | ✓ | ✓ | ✓ | (inherited) / — | 1 |
| 6.5 | Reopen closed tab / recently closed (history) | ✓ | ✓ | ✓ | (inherited) / — | 1 |
| 6.6 | Warn before closing a window with several tabs | ✓ | ✓ | ✓ | verify / `browser.tabs.warnOnClose` | 2 |
| 6.7 | Close window when the last tab closes | ✓ | ✓ | ✓ | verify / `browser.tabs.closeWindowWithLastTab` | 2 |
| 6.8 | Open links in a new tab in the background vs foreground | ✓ | ✓ | ✓ | verify / `browser.tabs.loadInBackground` | 2 |
| 6.9 | Tab hover preview (image + title card) | ✓ | ✓ | ✓ | verify / — | 2 |
| 6.10 | Split screen / side-by-side tabs | ~ | — | ✓ | — / — | Later |

Notes:
- Firefox reorganised its Tabs settings in v147 into Opening, Interaction
  and Closing. Brave added Containers in 1.92 (see 1.28). Chrome's tab
  groups sync across devices when history + tabs sync is on.
- 6.10: Firefox has a split-view; Chrome has none built in. Low priority
  for DAF.

## 7. Performance

| # | Setting | C | B | F | Chromium pref / Firefox pref | Phase |
|---|---|---|---|---|---|---|
| 7.1 | Memory Saver (sleep idle tabs; Balanced / Maximum) | ✓ | ✓ | ✓ | verify (`performance_tuning.memory_saver_mode`) / `browser.tabs.unloadOnLowMemory` (verify) | 1 |
| 7.2 | Sites to always keep active (Memory Saver exceptions) | ✓ | ✓ | ✓ | verify / — | 1 |
| 7.3 | Energy Saver (cut background work on battery) | ✓ | ✓ | ~ | verify / — | 2 |
| 7.4 | Preload pages for faster browsing (prediction service) | ✓ | ✓ | ✓ | verify (`network_prediction_options`) / `network.prefetch-next` | 2 |
| 7.5 | Hardware acceleration (GPU) on/off | ✓ | ✓ | ✓ | verify (`hardware_acceleration_mode_enabled`) / `gfx.webrender.enabled`, `layers.acceleration.disabled` | 1 |
| 7.6 | Task manager (per-tab CPU / memory, end process) | ✓ | ✓ | ✓ | (inherited) / — | 1 |
| 7.7 | Performance dashboard on the new-tab page (memory saved) | — | ✓ | — | DAF-only (dashboard stats) / — | 1 |
| 7.8 | Limit background tab timers / throttle hidden tabs | ✓ | ✓ | ✓ | (inherited flags) / — | Later |

Notes:
- Speed is a standing owner order: fast startup, fast pages, low memory.
  Memory Saver on by default (Balanced) is a Phase 1 must, and the DAF
  Dashboard already shows "Data saved / Time saved" counters — 7.7 is the
  same idea surfaced in Settings.
- Chrome's Memory Saver gained Balanced/Maximum levels in 2026 guides;
  verify the exact pref values in the Chromium source at build time.

## 8. Accessibility

| # | Setting | C | B | F | Chromium pref / Firefox pref | Phase |
|---|---|---|---|---|---|---|
| 8.1 | Live captions (auto captions for audio/video) | ✓ | ✓ | — | verify / — | Later |
| 8.2 | Captions style / size (for video) | ✓ | ✓ | — | verify / — | Later |
| 8.3 | Page zoom default + text scaling | ✓ | ✓ | ✓ | see 2.9 / `browser.zoom.*`, `font.size.*` | 1 |
| 8.4 | Force high-contrast / override page colours | ✓ | ✓ | ✓ | verify / `browser.display.use_system_colors`, `browser.display.background_color` | 2 |
| 8.5 | Caret browsing (move a text cursor with the keyboard) | ✓ | ✓ | ✓ | verify / `accessibility.browsewithcaret` | 2 |
| 8.6 | Screen-reader / accessibility services support | ✓ | ✓ | ✓ | (inherited) / — | 1 |
| 8.7 | Reduce motion / reduce animations | ✓ | ✓ | ✓ | verify / `ui.prefersReducedMotion` | 2 |
| 8.8 | Underline links / always show focus outlines | ~ | ~ | ✓ | verify / `browser.display.*` | 2 |

## 9. Sync & accounts

| # | Setting | C | B | F | Chromium pref / Firefox pref | Phase |
|---|---|---|---|---|---|---|
| 9.1 | Sign in and sync (bookmarks, history, passwords, tabs, settings) | ✓ | ✓ | ✓ | `sync.*` / `services.sync.*` | 2 |
| 9.2 | Choose what syncs (per-category toggles) | ✓ | ✓ | ✓ | `sync.keep_everything_synced` (+ per-type) / `services.sync.engine.*` | 2 |
| 9.3 | Sync encryption (account password / custom passphrase) | ✓ | ✓ | ✓ | `sync.*` / `services.sync.prefs.*` | 2 |
| 9.4 | Sync without an account (sync chain / recovery code) | — | ✓ | — | — / — | Later |
| 9.5 | Multiple profiles (separate cookies, extensions, sign-in) | ✓ | ✓ | ✓ | (profile manager) / `profile.*` | 2 |
| 9.6 | Guest profile (no data kept) | ✓ | ✓ | — | (inherited) / — | 2 |
| 9.7 | Manage account / sign out / turn sync off | ✓ | ✓ | ✓ | (inherited) / — | 2 |
| 9.8 | Sync activity / synced devices list | ✓ | ✓ | ✓ | (inherited) / — | Later |

Notes:
- 9.1 needs **Google API keys** for Sync to work in a Chromium fork (owner
  decision, open — see §14). Without them, the Web Store still works but
  sign-in/sync does not. Brave's no-account sync chain (9.4) is the model
  if DAF ever wants sync without Google.
- Profiles (9.5) already exist in the APK study (Guest + local profiles).

## 10. Autofill & passwords

| # | Setting | C | B | F | Chromium pref / Firefox pref | Phase |
|---|---|---|---|---|---|---|
| 10.1 | Offer to save passwords on/off | ✓ | ✓ | ✓ | `profile.password_manager_enabled` / `signon.rememberSignons` | 1 |
| 10.2 | Password manager (view, edit, delete, search saved logins) | ✓ | ✓ | ✓ | (inherited) / — | 1 |
| 10.3 | Auto sign-in (fill credentials without asking) | ✓ | ✓ | ✓ | `credentials_enable_service` (verify) / `signon.autofillForms` | 2 |
| 10.4 | Passkeys (create + use, Windows Hello) | ✓ | ✓ | ✓ | (inherited) / — | 2 |
| 10.5 | Password check-up (compromised / weak / reused passwords) | ✓ | ✓ | ✓ | (inherited) / — | 2 |
| 10.6 | Autofill addresses (save + fill street addresses) | ✓ | ✓ | ✓ | `autofill.profile_enabled` / `extensions.formautofill.addresses.enabled` | 1 |
| 10.7 | Autofill payment methods (save + fill cards) | ✓ | ✓ | ✓ | `autofill.credit_card_enabled` / `extensions.formautofill.creditCards.enabled` | 2 |
| 10.8 | Import passwords (CSV / from another browser) | ✓ | ✓ | ✓ | (importer) / (importer) | 2 |

Notes:
- 10.7 payment autofill is Phase 2, not Phase 1: card data raises
  phishing/abuse risk and needs the password-check flow finished first.

## 11. Languages

| # | Setting | C | B | F | Chromium pref / Firefox pref | Phase |
|---|---|---|---|---|---|---|
| 11.1 | Browser interface language | ✓ | ✓ | ✓ | `intl.app_locale` (verify) / `intl.locale.requested` | 1 |
| 11.2 | Preferred languages for web pages (Accept-Language order) | ✓ | ✓ | ✓ | `intl.accept_languages` / `intl.accept_languages` | 1 |
| 11.3 | Offer to translate pages + translate target language | ✓ | ✓ | ✓ | `translate.enabled` / `browser.translations.*` | 2 |
| 11.4 | Never translate these languages / sites | ✓ | ✓ | ✓ | `translate_blocked_languages` (verify) / — | 2 |
| 11.5 | Spell check on/off + spell-check languages | ✓ | ✓ | ✓ | `spellcheck.use_spelling_service` (verify) / `layout.spellcheckDefault` | 2 |
| 11.6 | Urdu input: phonetic keyboard on/off (**default ON**) | — | — | — | DAF-only: `daf.urdu.phonetic_keyboard` (new) | 1 |
| 11.7 | Urdu input: Roman Urdu → Urdu conversion (when keyboard is OFF) | — | — | — | DAF-only (APK behaviour) | 1 |

Notes:
- 11.6/11.7 are DAF-only and already decided: phonetic keyboard default ON
  (a=ا, b=ب, s=س, q=ق; Shift for آ, ص, ڈ, ٹ), shown in the dashboard box
  and the toolbar popup. OFF restores the Roman Urdu conversion method.
- No other desktop browser ships a built-in Urdu phonetic keyboard. This is
  DAF's distinctive feature — keep it visible in Settings, not buried.

## 12. System

| # | Setting | C | B | F | Chromium pref / Firefox pref | Phase |
|---|---|---|---|---|---|---|
| 12.1 | Continue running background apps when the browser is closed | ✓ | ✓ | — | verify / — | 2 |
| 12.2 | Hardware acceleration (see also 7.5) | ✓ | ✓ | ✓ | verify / `layers.acceleration.disabled` | 1 |
| 12.3 | Use a proxy / system proxy settings | ✓ | ✓ | ✓ | (OS dialog) / `network.proxy.*` | 2 |
| 12.4 | Open the computer's proxy settings | ✓ | ✓ | ✓ | (OS) / — | 2 |
| 12.5 | Print settings (default printer, headers/footers, background graphics) | ✓ | ✓ | ✓ | (inherited) / — | 1 |
| 12.6 | Network: connection type, offline mode | ~ | ~ | ✓ | verify / `network.manage-offline-status` | Later |
| 12.7 | Digital Rights Management (DRM / protected content, Widevine) | ✓ | ✓ | ✓ | `profile.default_content_setting_values.protected_media_identifier` / `media.eme.enabled` | 2 |

Notes:
- 12.7 Widevine is a licensing question, not just a toggle: HD playback on
  streaming sites cannot be promised until the licence is resolved (see §14).

## 13. Reset & about

| # | Setting | C | B | F | Chromium pref / Firefox pref | Phase |
|---|---|---|---|---|---|---|
| 13.1 | Reset settings to defaults (keeps bookmarks/passwords) | ✓ | ✓ | ✓ | (inherited) / — | 1 |
| 13.2 | Restore settings to original defaults (full reset) | ✓ | ✓ | ✓ | (inherited) / — | 1 |
| 13.3 | About page: version, Chromium version, update check | ✓ | ✓ | ✓ | (inherited) / — | 1 |
| 13.4 | Update channel / check for updates (GitHub Releases) | ✓ | ✓ | ✓ | DAF-only (auto-update) / — | 2 |
| 13.5 | Report an issue / send feedback (no telemetry by design) | ✓ | ✓ | ✓ | DAF-only (GitHub issues link) / — | 2 |

Notes:
- DAF sends no telemetry and no usage pings — by design, and stated in the
  Privacy Policy. Any "send feedback" control must be an explicit user
  action (opens GitHub issues), never silent reporting.

---

## 14. DAF-only settings

Settings no other browser has, from the approved template and the APK study.
All are Phase 1 unless marked otherwise. Preference keys are DAF's own
(`daf.*` namespace, to be created in the fork).

| # | Setting | Default | Notes |
|---|---|---|---|
| D.1 | DAF Guard level: Off / Standard / Strict | Standard | Native blocking; Strict blocks more, may break some sites (mirrors the Standard/Strict idea, DAF's own levels). |
| D.2 | DAF Guard per-site switch (address-bar panel) | On everywhere | Turn off for one site only, e.g. a bank or video service. |
| D.3 | DAF Guard counters on the dashboard (trackers / ads / data / time saved) | On | The 4 stat cards with sparklines; counts are local only. |
| D.4 | DAF Guard IP / Location / Time Zone toggles | Location OFF, others ON | From the APK's Privacy Shield card, renamed DAF Guard. |
| D.5 | DAF Dashboard as homepage / new-tab page | On | Header → search pill → clock/weather → stats → Quick Grid → Guard → DAF Urdu → Quick Tools + Library. |
| D.6 | Dashboard wallpaper: Plain / DAF Green gradient / Dark / Sand | Plain (Light mode) | Gradient is teal `#0a7d6e` → green `#3f9e1d` → `#8bd300` (APK values). |
| D.7 | Dashboard layout: drag cards to rearrange, layout saved | On | Cards and stats draggable; layout persists per profile. |
| D.8 | Quick Grid tiles: up to 11 + Add tile, edit / remove | Google, YouTube, Wikipedia, DuckDuckGo, Gmail, Facebook, WhatsApp, GitHub | Full-width row; tile order saved. |
| D.9 | Phonetic Urdu keyboard on/off | **ON** | See 11.6. Shows in the dashboard box and the toolbar popup. |
| D.10 | DAF Urdu tool (Urdu converter / typing box on the dashboard) | On | Centred, special design (approved template). |
| D.11 | Quick Tools row (customise which tools show) | On | One centred row with Library, below DAF Urdu. |
| D.12 | Library panel (bookmarks, history, downloads in one place) | On | From the APK's Library card. |
| D.13 | HyperDAF panel links (marketplace, support) on the dashboard | On, removable | Static, labelled, removable links to HyperDAF's own marketplace. No tracking, no hijacking — see the earning plan. |
| D.14 | Weather source / location for the dashboard clock strip | Auto (device) | Phase 2. Needs a free weather source decision; never send location without consent. |
| D.15 | DAF Guard filter lists (regional lists, custom rules) | Built-in lists on | Phase 2 (see 1.5). |

---

## 15. The 10 highest-priority settings for the first release

In order. These are the settings that must work on day one, because they are
DAF's promise (private, fast, Urdu-ready) or because users expect them in any
modern browser.

1. **DAF Guard blocking level + per-site switch (D.1, D.2, 1.1–1.3)** — the
   core promise. Standard on by default; Strict available; one-site off
   switch in the address-bar panel.
2. **Block third-party cookies by default (1.7)** — the single biggest
   tracking cut, with per-site exceptions.
3. **HTTPS-only mode on by default (1.13)** — `https_only_mode_enabled`.
4. **Safe Browsing Standard on by default (1.11)** — `safebrowsing.enabled`.
5. **Default search engine choice + address-bar suggestions (3.2–3.4)** —
   visible, easy to change, never locked.
6. **Startup behaviour (6.1)** — DAF Dashboard by default; restore session
   and specific pages as choices.
7. **Password manager: offer to save + view/edit (10.1–10.2)** — Chromium's
   built-in manager, surfaced in Settings.
8. **Downloads: location + ask-where-to-save (5.1–5.2)** — basic, expected,
   often the first thing a new user changes.
9. **Memory Saver on by default, Balanced (7.1–7.2)** — the speed promise
   made real; exceptions list for sites that must stay live.
10. **Phonetic Urdu keyboard toggle, default ON (11.6, D.9)** — DAF's
    distinctive feature; must be findable in Settings, not buried.

---

## 16. Open questions

1. **Google API keys for Sync (9.1–9.3):** sign-in/sync needs the owner's
   Google Cloud decision. Without keys, Sync does not work. Is a no-account
   sync chain (Brave's model, 9.4) worth building instead, later?
2. **Safe Browsing Enhanced (1.12):** offer it at all? It sends URL data to
   Google. Default must stay Standard; Enhanced, if offered, needs a clear
   privacy note.
3. **Default search engine (3.2):** which engine ships as the default?
   No search deal exists at launch; the choice is a product decision.
4. **Widevine DRM (12.7):** HD streaming cannot be promised until the
   licence is resolved. Ship the toggle off, or ship without Widevine in v1?
5. **Telemetry:** confirmed none — but verify at build time that no usage
   ping, crash report or product-analytics call survives from Chromium
   defaults (Brave ships P3A; DAF must not).
6. **Filter lists for DAF Guard (1.5, D.15):** which built-in lists? Which
   licence do they carry? Can they be updated without a browser release?
7. **Weather source (D.14):** which free source for the dashboard clock
   strip, and does it need the user's location? Needs a consent-first design.
8. **Payment autofill (10.7):** ship in Phase 2 only after the password
   check-up flow (10.5) is done — or defer further?
9. **AI assistant:** Chrome, Brave (Leo) and Firefox (AI Controls) all ship
   one in 2026. DAF should decide explicitly: not in v1; revisit later,
   default off if ever added.
10. **"Do Not Track" (1.15):** most sites ignore it. Keep the toggle for
    completeness, or drop it to keep Settings clean?
11. **Pref-key verification:** every key marked **verify** above must be
    confirmed against the Chromium source tree DAF actually builds from
    (keys move between releases). Re-check at the first build.

---

## Sources

- Chrome versions: patchletter.com (Chrome 159.0.8154.34, stable, 25 Nov
  2026) and Google Chrome Releases blog via press coverage (158.0.8127.88/.89,
  23 Nov 2026, CVE-2026-134401).
- Brave versions and Shields behaviour: Brave release notes via reviews
  (1.100.58 desktop, 18 Nov 2026; 1.98 on Chromium 156; 1.97.57 on
  Chromium 155); Brave help pages on Shields (Standard/Aggressive,
  fingerprinting, HTTPS upgrade, cookie blocking, filter lists, per-site
  panel), Memory Saver (System → Performance), Energy Saver (System →
  Power), Containers (1.92, July 2026), Sync chain (no account).
- Firefox settings structure and versions: Mozilla Support, "Firefox
  settings, preferences and other options" (updated 13 Oct 2026; new panel
  layout from June 2026); Firefox 161 release notes (24 Nov 2026); Firefox
  162 scheduled 8 Dec 2026 (Mozilla release calendar); Firefox 147 tab
  settings reorganisation (Opening / Interaction / Closing).
- Chromium preference keys: `chrome/common/pref_names.cc` and
  `pref_names.h` (chromium.googlesource.com, checked 1 Dec 2026) for
  `homepage`, `homepage_is_newtabpage`, `profile.password_manager_enabled`,
  `safebrowsing.enabled`, `search.suggest_enabled`,
  `webkit.webprefs.javascript_enabled`, `session.restore_on_startup`,
  `download_restrictions`, `https_only_mode_enabled`,
  `profile.default_content_setting_values.protected_media_identifier`;
  Pydoll browser-preferences guide for `download.default_directory`,
  `download.prompt_for_download`, `intl.accept_languages`,
  `profile.default_content_setting_values.images`.
- Chrome Performance: Google Help / 2026 guides for Memory Saver
  (Balanced/Maximum, always-keep-active list), Energy Saver (on unplug or
  at 20% battery), tab groups and synced tab groups.
- Chrome privacy: 2026 checklists for Safe Browsing (Standard/Enhanced),
  third-party cookies, HTTPS-Only Mode ("Always use secure connections"),
  Secure DNS, site permissions, Safety Check. Note: Google announced in
  October 2025 it was retiring Privacy Sandbox ad technologies (Topics)
  and keeping third-party cookies in Chrome.
- DAF template and decisions: `PROJECT-HANDOVER.md` §6 and
  `PRODUCT-README.md` in `~/workspace/daf-browser/docs/`; APK study
  (`~/workspace/research_notes/daf-browser-apk-desktop/`).

*End of file. Update after every release: move settings between phases as
they ship, and add anything new Chrome, Brave or Firefox ship.*
