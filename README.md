# Omalauncher

Персональная сборка на базе Omalauncher **v2.3.0**. Исходный коммит `56c15a2c84a114504c074882c7bb828baeb3965a`. [Версия оригинала](https://github.com/SimonSchubert/omalauncher/releases/tag/v2.3.0)

## Upstream v2.3.0

The upstream 2.2.0 and 2.3.0 changes are integrated while preserving the personal drawer, groups, and tasks widget. OWL 35 adds panel bar customization alongside the personal panel back/close and input capitalization features. See [the upstream changelog](CHANGELOG.md). The upstream backup does not include the separate drawer-groups catalog; keep that file backed up as before.

## Что изменилось в 1.22.1

- При закрытии панели приложений сбрасываются поиск, открытая группа и временные режимы редактирования. При следующем открытии виден основной список.
- В открытой группе жест «Назад» возвращает к списку приложений и групп. Следующий жест закрывает панель. Кнопка «Назад» внутри группы убрана.
- При добавлении задачи в «Дела» пустое поле запрашивает у клавиатуры заглавную первую букву. Для этого в OWL 34 добавлено свойство `Input.capitalize`.

## Переустановка

APK и контрольная сумма лежат в [релизах](https://github.com/Caelzin/omalauncher/releases). У этой сборки своя подпись. Для перехода с Google Play потребуется переустановка после резервного копирования.

При восстановлении перенесите данные задач и групп из резервной копии. Для `drawer.owl` и `20-tasks.owl` используйте версии из новой сборки, чтобы старые файлы из архива не затёрли исправления. Группы хранятся в `~/.config/omalauncher/drawer-groups/catalog.json`, состояние виджетов входит в `widget-state.json`.

Проект распространяется по [лицензии MIT](LICENSE). Лицензии сторонних компонентов описаны отдельно. [THIRD_PARTY.md](THIRD_PARTY.md)
