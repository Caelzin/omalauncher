# Translations

How the launcher's text should read in each language. Read this before adding or
changing anything in `app/src/main/res/values-*/`. `TranslationsTest` checks what
a test can: missing strings, placeholders, plural forms and the wrong form of
address. This fork keeps English and Russian only.

## Everywhere

- Translate what the English means on its screen, not its words. The comments in
  `res/values/strings_*.xml` say where a string shows.
- The tone is casual, short and plain. No official or marketing language.
- Labels sit in narrow rows. If a translation is much longer than the English,
  look for a shorter word.
- Where the English starts in lower case, so does the translation, except for
  names and acronyms (GPU, SMS) and what the language always capitalizes.
- Linux is written as in the English string, `linux` or `Linux`.
- Keep as they are: names (Omalauncher, Omaracle, Omarchy, Arch, Claude Code, GitHub),
  commands, paths, file names and `owl`.
- Keep every placeholder (`%1$s`). They may move. A plural form that stands for
  exactly one number may leave the number out. A form that also covers other
  numbers (Russian `one`: 1, 21, 31) keeps it.
- `%1$s` is often a name whose gender and ending you don't know. Build the
  sentence so it needs neither. The same goes for a value like "nothing", which
  needs a negated verb in some languages: `drawer: %1$s` always works.

## Address

| Folder | Language | Address |
|---|---|---|
| ru | Russian | formal: вы, lower case |

## Terms

One thing has one name. The strings that name a thing are the glossary, so look
the word up there and use the same one inside sentences:

| Thing | String |
|---|---|
| widget, full-screen widget, app | `store_kind_widget`, `store_kind_face`, `store_kind_app` |
| panel, keybar, strip | `store_kind_panel`, `store_kind_keybar`, `store_kind_strip` |
| wallpaper, theme | `store_kind_wallpaper`, `style_theme` |
| home screen, the home page | `style_home_screen`, `pages_home` |
| the home folder (`/root`) | `files_home` |
| page, gesture, package | `settings_pages`, `settings_gestures`, `packages_title` |
| coding agent | `settings_agents` |
| store, launcher | `store_widgets_title`, `settings_launcher_updates` |
| retry, remove, uninstall | `settings_retry`, `store_remove`, `store_uninstall` |

`grep -rh 'name="store_kind_face"' app/src/main/res/values-*` shows one in every
language.
