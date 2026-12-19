# Conflict analysis (full)

Total conflicted files: 43

| file | hunks | conflict lines | total lines |
|---|---|---|---|
| `app/src/main/res/values-ru/strings.xml` | 1 | 825 | 3438 |
| `app/src/main/res/values/strings.xml` | 1 | 234 | 3421 |
| `app/src/main/java/me/rerere/rikkahub/ui/pages/setting/SettingPreferencesUIPage.kt` | 3 | 127 | 1404 |
| `app/src/main/java/me/rerere/rikkahub/service/ChatService.kt` | 2 | 116 | 3816 |
| `app/src/main/java/me/rerere/rikkahub/ui/components/message/ChatMessageNerdLine.kt` | 4 | 103 | 436 |
| `app/src/main/java/me/rerere/rikkahub/ui/pages/chat/ChatPage.kt` | 4 | 96 | 968 |
| `app/src/main/java/me/rerere/rikkahub/ui/components/ui/ChainOfThought.kt` | 3 | 92 | 999 |
| `app/src/main/java/me/rerere/rikkahub/RouteActivity.kt` | 4 | 87 | 1120 |
| `app/src/main/java/me/rerere/rikkahub/ui/components/ui/TTSController.kt` | 4 | 50 | 272 |
| `ai/src/main/java/me/rerere/ai/provider/providers/openai/ResponseAPI.kt` | 2 | 49 | 1047 |
| `app/src/main/java/me/rerere/rikkahub/utils/TimeUtil.kt` | 1 | 43 | 113 |
| `app/src/main/java/me/rerere/rikkahub/ui/pages/chat/ChatDrawerVM.kt` | 1 | 39 | 192 |
| `app/src/main/java/me/rerere/rikkahub/data/datastore/DefaultProviders.kt` | 1 | 37 | 642 |
| `app/src/main/java/me/rerere/rikkahub/ui/components/ai/CompressContextDialog.kt` | 1 | 36 | 276 |
| `app/src/main/java/me/rerere/rikkahub/ui/pages/setting/SettingProviderPage.kt` | 2 | 34 | 1135 |
| `app/src/main/java/me/rerere/rikkahub/ui/components/richtext/HighlightCodeBlock.kt` | 1 | 33 | 537 |
| `ai/src/main/java/me/rerere/ai/provider/providers/google/GoogleProvider.kt` | 4 | 26 | 1167 |
| `app/src/main/java/me/rerere/rikkahub/ui/components/message/ChatMessageTools.kt` | 2 | 26 | 861 |
| `app/src/main/java/me/rerere/rikkahub/data/repository/ConversationRepository.kt` | 2 | 23 | 800 |
| `app/src/main/java/me/rerere/rikkahub/ui/pages/chat/ChatDrawer.kt` | 2 | 21 | 1140 |
| `app/src/main/java/me/rerere/rikkahub/ui/pages/chat/ConversationExport.kt` | 1 | 20 | 923 |
| `app/src/main/java/me/rerere/rikkahub/ui/pages/assistant/detail/AssistantLocalToolPage.kt` | 2 | 17 | 1764 |
| `app/src/main/java/me/rerere/rikkahub/ui/pages/chat/ConversationList.kt` | 3 | 15 | 468 |
| `app/src/main/java/me/rerere/rikkahub/ui/pages/imggen/ImgGenPage.kt` | 3 | 15 | 924 |
| `app/src/main/java/me/rerere/rikkahub/ui/pages/webview/WebViewPage.kt` | 3 | 15 | 216 |
| `app/src/main/java/me/rerere/rikkahub/di/ViewModelModule.kt` | 1 | 13 | 163 |
| `gradle/libs.versions.toml` | 2 | 13 | 231 |
| `app/src/main/java/me/rerere/rikkahub/data/db/AppDatabaseFactory.kt` | 2 | 10 | 63 |
| `app/src/main/java/me/rerere/rikkahub/ui/components/message/ChatMessage.kt` | 1 | 10 | 771 |
| `app/src/main/java/me/rerere/rikkahub/ui/components/message/ChatMessageBranch.kt` | 2 | 10 | 109 |
| `app/src/main/java/me/rerere/rikkahub/ui/components/richtext/Markdown.kt` | 2 | 10 | 459 |
| `app/src/main/java/me/rerere/rikkahub/ui/pages/setting/SettingProviderDetailPage.kt` | 2 | 10 | 1932 |
| `ui/src/main/java/me/rerere/ui/components/Select.kt` | 2 | 10 | 194 |
| `README.md` | 1 | 9 | 303 |
| `app/src/main/java/me/rerere/rikkahub/ui/components/message/ChatMessageReasoning.kt` | 1 | 9 | 299 |
| `app/build.gradle.kts` | 1 | 7 | 415 |
| `ai/src/main/java/me/rerere/ai/provider/providers/openai/ChatCompletionsAPI.kt` | 1 | 5 | 1056 |
| `app/src/main/java/me/rerere/rikkahub/ui/components/ai/ModelList.kt` | 1 | 5 | 962 |
| `app/src/main/java/me/rerere/rikkahub/ui/components/ui/Emoji.kt` | 1 | 5 | 338 |
| `app/src/main/java/me/rerere/rikkahub/ui/components/ui/ErrorCard.kt` | 1 | 5 | 220 |
| `app/src/main/java/me/rerere/rikkahub/ui/components/ui/UIAvatar.kt` | 1 | 5 | 396 |
| `app/src/main/java/me/rerere/rikkahub/utils/UpdateChecker.kt` | 1 | 5 | 229 |
| `ui/src/main/res/values-ru/strings.xml` | 1 | 5 | 38 |

## All hunks

### FILE: app/src/main/res/values-ru/strings.xml (1 hunks, 825 lines)

#### HUNK 1 (line 2613)
```
<<<<<<< HEAD

  <!-- Ошибки выбора провайдера, модели и ассистента: попадают в карточку ошибки в чате -->
  <string name="error_no_chat_model_selected">Модель для чата не выбрана. Укажите её в Настройки → Модели по умолчанию или отправьте /model в Telegram.</string>
  <string name="error_model_provider_missing">У модели «%1$s» нет провайдера. Выберите другую модель в настройках или через /model.</string>
  <string name="error_provider_disabled">Провайдер «%1$s» отключён — отправка невозможна. Включите его в Настройки → Провайдеры или выберите другую модель через /model.</string>
  <string name="error_compression_model_unavailable">Нет ни одного включённого провайдера для сжатия. Укажите другую модель в поле «Модель для сжатия» в настройках.</string>
  <string name="error_provider_not_found">Провайдер не найден</string>
  <string name="error_provider_disabled_compression">Провайдер «%1$s» отключён — сжатие невозможно. Включите его в Настройки → Провайдеры или выберите другую модель для сжатия.</string>
  <string name="error_compressed_summary_failed">Не удалось получить сжатое описание</string>
  <string name="error_image_model_not_selected">Модель для изображений не выбрана. Укажите её в Настройки → Модели.</string>
  <string name="error_unknown">Неизвестная ошибка</string>

  <!-- Буфер обмена, ссылки, обновления, файлы -->
  <string name="error_clipboard_write_failed">Не удалось записать в буфер обмена</string>
  <string name="error_open_url_failed">Не удалось открыть ссылку: %1$s</string>
  <string name="error_update_failed">Не удалось установить обновление</string>
  <string name="error_export_failed">Экспорт не удался: %1$s</string>
  <string name="error_import_failed">Импорт не удался: %1$s</string>
  <string name="error_crop_failed">Не удалось обрезать изображение: %1$s</string>
  <string name="error_invalid_font_file">Файл не похож на шрифт</string>
  <string name="error_backup_restore_failed">Восстановление из резервной копии не удалось. Данные на месте — попробуйте импортировать копию ещё раз.</string>
  <string name="error_cherry_studio_no_providers">В этой резервной копии Cherry Studio нет провайдеров для импорта</string>
  <string name="provider_account_imported">Сервисный аккаунт импортирован</string>
  <string name="provider_account_import_failed">Не удалось импортировать: %1$s</string>

  <!-- Ошибки файлов и терминала рабочей области -->
  <string name="workspace_error_create_document">Не удалось создать файл назначения</string>
  <string name="workspace_error_open_document">Не удалось открыть файл назначения</string>
  <string name="workspace_error_export_failed">Экспорт не удался</string>
  <string name="workspace_error_export_file_failed">Не удалось экспортировать файл</string>
  <string name="workspace_error_export_folder_failed">Не удалось экспортировать папку</string>
  <string name="workspace_error_export_item">%1$s: %2$s</string>
  <string name="workspace_error_export_summary">Экспортировано %1$d из %2$d файлов</string>
  <string name="workspace_error_export_failed_detail">Экспорт не удался: %1$s</string>
  <string name="workspace_error_load_files">Не удалось загрузить файлы рабочей области</string>
  <string name="workspace_error_delete_failed">Не удалось удалить</string>
  <string name="workspace_error_import_file_failed">Не удалось импортировать</string>
  <string name="workspace_error_rootfs_install_failed">Не удалось установить Rootfs</string>
  <string name="workspace_error_command_failed">Команда не выполнилась</string>
  <string name="workspace_error_read_file_failed">Не удалось прочитать файл</string>
  <string name="workspace_error_save_failed">Не удалось сохранить</string>
  <string name="workspace_file_editor_saved">Сохранено</string>
  <string name="workspace_file_editor_source">Исходник</string>
  <string name="workspace_file_editor_preview">Просмотр</string>
  <string name="workspace_detail_export_result_title">Результат экспорта</string>
  <string name="workspace_detail_cancel_selection">Отменить выбор</string>
  <string name="workspace_detail_select_all">Выбрать все</string>
  <string name="workspace_detail_deselect_all">Снять выделение</string>
  <string name="workspace_detail_export_selected">Экспорт (%1$d)</string>
  <string name="workspace_detail_exporting_progress">Экспорт %1$d/%2$d</string>
  <string name="workspace_detail_select_file">Выбрать файл</string>

  <!-- Авторизация MCP через OAuth -->
  <string name="mcp_oauth_required">Нужна авторизация</string>
  <string name="mcp_oauth_authorize">Авторизоваться</string>
  <string name="mcp_oauth_pending">Ждём завершения в браузере…</string>
  <string name="mcp_oauth_cancel">Отменить авторизацию</string>

  <string name="common_enable">Включить</string>
  <string name="setting_provider_page_added">Уже добавлено</string>
  <string name="setting_page_qq_group_copied">Номер группы скопирован</string>

  <!-- Каналы уведомлений и их тексты -->
  <string name="notification_channel_scheduled_jobs">Задачи по расписанию</string>
  <string name="notification_channel_telegram_bot">Telegram-бот</string>
  <string name="notification_channel_telegram_errors">Ошибки Telegram-бота</string>
  <string name="notification_channel_media_playback">Воспроизведение</string>
  <string name="notification_channel_media_playback_desc">Показывает управление воспроизведением</string>
  <string name="notification_channel_autonomous_run">Восстановление автономных запусков</string>
  <string name="notification_scheduled_job_failed_title">Задача по расписанию не выполнилась</string>
  <string name="notification_scheduled_job_failed_text">%1$s: %2$s</string>
  <string name="notification_telegram_listening_title">Telegram-бот слушает</string>
  <string name="notification_telegram_routing_body">Входящие сообщения идут в RikkaHub</string>
  <string name="notification_telegram_rejected_sender">Отправитель %1$s (чат %2$s) отклонён. Если это были вы, добавьте его в белый список.</string>
  <string name="notification_telegram_disabled_title">Telegram-бот отключён</string>
  <string name="notification_telegram_token_rejected">Токен отклонён (HTTP %1$d). Укажите новый в Настройки → Telegram-бот.</string>
  <string name="notification_telegram_token_rejected_long">Telegram вернул %1$d: %2$s. Бот отключён, чтобы не тратить попытки. Укажите новый токен в Настройки → Telegram-бот и включите его снова.</string>
  <string name="notification_autonomous_run_interrupted_one">Автономный запуск был прерван</string>
  <string name="notification_autonomous_run_interrupted_many">Прервано автономных запусков: %1$d</string>
  <string name="notification_autonomous_run_interrupted_text">Приложение было остановлено посреди запуска (%1$s). Если это повторяется, проверьте белый список батареи и настройки foreground-сервисов.</string>
  <!-- добор локализации: экран Doctor, настройки, права, провайдеры, инструменты -->
  <string name="accessibility_add_provider">Добавить провайдера</string>
  <string name="accessibility_add_quick_message">Добавить быстрое сообщение</string>
  <string name="accessibility_add_reference_image">Добавить референсное изображение</string>
  <string name="accessibility_add_skill">Добавить навык</string>
  <string name="accessibility_add_workspace">Добавить рабочую область</string>
  <string name="accessibility_app_logo">Логотип приложения</string>
  <string name="accessibility_chat_options">Параметры чата</string>
  <string name="accessibility_clear_model_selection">Сбросить выбор модели</string>
  <string name="accessibility_clear_text">Очистить текст</string>
  <string name="accessibility_code_view">Просмотр кода</string>
  <string name="accessibility_copy_error_message">Скопировать текст ошибки</string>
  <string name="accessibility_copy_prompt">Скопировать промпт</string>
  <string name="accessibility_copy_table">Скопировать таблицу</string>
  <string name="accessibility_cost">Стоимость</string>
  <string name="accessibility_developer_options">Параметры разработчика</string>
  <string name="accessibility_discord">Discord</string>
  <string name="accessibility_download_table">Скачать таблицу</string>
  <string name="accessibility_duration">Длительность</string>
  <string name="accessibility_edit_assistant">Редактировать ассистента</string>
  <string name="accessibility_edit_avatar">Редактировать аватар</string>
  <string name="accessibility_edit_model">Редактировать модель</string>
  <string name="accessibility_edit_nickname">Изменить никнейм</string>
  <string name="accessibility_edit_override">Редактировать переопределение</string>
  <string name="accessibility_expand_options">Развернуть параметры</string>
  <string name="accessibility_forward">Вперёд</string>
  <string name="accessibility_hide_password">Скрыть пароль</string>
  <string name="accessibility_import_skill">Импортировать навык</string>
  <string name="accessibility_input_tokens">Входящие токены</string>
  <string name="accessibility_loading">Загрузка</string>
  <string name="accessibility_messages">Сообщения</string>
  <string name="accessibility_more_options">Ещё</string>
  <string name="accessibility_navigate_up_directory">Перейти на уровень выше</string>
  <string name="accessibility_new_session">Новая сессия</string>
  <string name="accessibility_next_branch">Следующая ветка</string>
  <string name="accessibility_open_terminal">Открыть терминал</string>
  <string name="accessibility_output_tokens">Исходящие токены</string>
  <string name="accessibility_pinned">Закреплено</string>
  <string name="accessibility_previous_branch">Предыдущая ветка</string>
  <string name="accessibility_qq">QQ</string>
  <string name="accessibility_qr_code_value">QR-код: %1$s</string>
  <string name="accessibility_refresh_page">Обновить страницу</string>
  <string name="accessibility_refresh_workspace">Обновить рабочую область</string>
  <string name="accessibility_remove_attachment">Удалить вложение</string>
  <string name="accessibility_remove_override">Удалить переопределение</string>
  <string name="accessibility_search">Поиск</string>
  <string name="accessibility_show_password">Показать пароль</string>
  <string name="accessibility_speed">Скорость</string>
  <string name="accessibility_toggle_key_visibility">Показать или скрыть ключ</string>
  <string name="accessibility_toggle_token_visibility">Показать или скрыть токен</string>
  <string name="accessibility_tts_close">Закрыть проигрыватель</string>
  <string name="accessibility_tts_collapse">Свернуть элементы управления</string>
  <string name="accessibility_tts_expand">Развернуть элементы управления</string>
  <string name="accessibility_tts_fast_forward">Перемотать на 5 секунд вперёд</string>
  <string name="accessibility_tts_pause">Приостановить речь</string>
  <string name="accessibility_tts_play">Воспроизвести речь</string>
  <string name="accessibility_tts_stop">Остановить речь</string>
  <string name="assistant_page_local_tools_archive_desc">Создание и распаковка архивов .zip напрямую. В v1 пароли не поддерживаются. Работает с URI file:// и content://.</string>
  <string name="assistant_page_local_tools_archive_title">Архив (zip)</string>
  <string name="assistant_page_local_tools_external_storage_desc">Позволяет файловым инструментам работать с USB-накопителями, SD-картами, папкой «Загрузки» и облачным хранилищем. Для каждого дерева нужен разовый доступ через выбор файлов SAF.</string>
  <string name="assistant_page_local_tools_external_storage_title">Внешнее хранилище</string>
  <string name="assistant_page_local_tools_keyboard_desc">Управляет активным текстовым полем через приложение agent-keyboard с общей подписью: вводит и читает текст, нажимает клавиши, удаляет, двигает курсор и выделяет текст. 8 инструментов. Инструменты записи требуют подтверждения для каждого вызова.</string>
  <string name="assistant_page_local_tools_keyboard_setup_message">Для управления клавиатурой нужно установить приложение agent-keyboard И назначить его активной клавиатурой. Установите его, затем откройте Настройки → Система → Языки и ввод → Экранная клавиатура и переключитесь на agent-keyboard. Без этого все инструменты клавиатуры будут возвращать ошибку.</string>
  <string name="assistant_page_local_tools_keyboard_setup_title">Настройка agent-keyboard</string>
  <string name="assistant_page_local_tools_keyboard_status_installed">agent-keyboard установлено — назначьте его активной клавиатурой, чтобы использовать эти инструменты</string>
  <string name="assistant_page_local_tools_keyboard_status_not_installed">приложение agent-keyboard не установлено</string>
  <string name="assistant_page_local_tools_keyboard_title">Управление клавиатурой</string>
  <string name="assistant_page_local_tools_keystore_desc">Генерация ключей, подпись, шифрование и дешифрование через аппаратно защищённые ключи (Android Keystore). 7 инструментов.</string>
  <string name="assistant_page_local_tools_keystore_title">Keystore</string>
  <string name="assistant_page_local_tools_nfc_desc">Чтение и запись записей NDEF на метках NFC. Чтобы метка обнаружилась, приложение должно быть на переднем плане.</string>
  <string name="assistant_page_local_tools_nfc_title">NFC</string>
  <string name="assistant_page_local_tools_nfc_unavailable">На этом устройстве нет NFC-оборудования, поэтому эти инструменты нельзя включить.</string>
  <string name="assistant_page_local_tools_phone_use_restart_service">Выключите и снова включите «RikkaHub Phone Use» в настройках доступности</string>
  <string name="assistant_page_local_tools_phone_use_service_stopped">Система остановила службу доступности, хотя в настройках она по-прежнему значится включённой (некоторые телефоны так делают после того, как приложение смахнули из недавних). Выключите и снова включите этот переключатель, чтобы открыть настройки, затем выключите и включите там «RikkaHub Phone Use». Если закрепить RikkaHub в недавних приложениях и разрешить автозапуск, это не повторится.</string>
  <string name="assistant_page_local_tools_section_keyboard">Управление клавиатурой</string>
  <string name="assistant_page_local_tools_section_privileged">Привилегированные инструменты</string>
  <string name="assistant_page_local_tools_shizuku_desc">Выполняет команды оболочки с привилегиями Shizuku (UID оболочки, без root). Нужно установленное и запущенное приложение Shizuku; разрешение выдаётся в Настройки → Shizuku. Подтверждение нужно для каждого вызова.</string>
  <string name="assistant_page_local_tools_shizuku_title">Shizuku</string>
  <string name="assistant_page_local_tools_sms_send_desc">Программная отправка SMS. Требуется разрешение SEND_SMS. Подтверждение нужно для каждого вызова.</string>
  <string name="assistant_page_local_tools_sms_send_title">Отправка SMS</string>
  <string name="assistant_page_local_tools_wallpaper_desc">Устанавливает обои на главный экран или экран блокировки из локального изображения. Подтверждение нужно для каждого вызова.</string>
  <string name="assistant_page_local_tools_wallpaper_title">Обои</string>
  <string name="backup_page_webdav_insecure_http_warning">Этот адрес использует обычный http://. Имя пользователя и пароль WebDAV передаются с каждым запросом как незашифрованный Basic auth, и их может прочитать любой на пути следования. Используйте https://, если сервер это поддерживает.</string>
  <string name="chat_page_retrying">Повтор (%1$d/%2$d). Предыдущая ошибка: %3$s</string>
  <string name="doctor_cat_assistant">Активный ассистент</string>
  <string name="doctor_cat_database">База данных</string>
  <string name="doctor_cat_diagnostics">Диагностика</string>
  <string name="doctor_cat_maintenance">Обслуживание</string>
  <string name="doctor_cat_network">Сеть и провайдеры</string>
  <string name="doctor_cat_permissions">Разрешения</string>
  <string name="doctor_cat_services">Фоновые службы</string>
  <string name="doctor_cat_shizuku">Shizuku</string>
  <string name="doctor_cat_termux">Интеграция с Termux</string>
  <string name="doctor_cat_toolgroups">Группы инструментов</string>
  <string name="doctor_check_accessibility">Служба специальных возможностей</string>
  <string name="doctor_check_accessibility_bound">AccessibilityService подключён</string>
  <string name="doctor_check_agent_keyboard">Клавиатура агента</string>
  <string name="doctor_check_all_files">Доступ ко всем файлам</string>
  <string name="doctor_check_android">Android</string>
  <string name="doctor_check_app_build">Сборка приложения</string>
  <string name="doctor_check_app_launcher">Запуск приложений</string>
  <string name="doctor_check_assistant_count">Количество ассистентов</string>
  <string name="doctor_check_battery_whitelist">Белый список оптимизации батареи</string>
  <string name="doctor_check_bg_location">Геолокация в фоне</string>
  <string name="doctor_check_bluetooth">Подключение по Bluetooth</string>
  <string name="doctor_check_browser">Браузер</string>
  <string name="doctor_check_browser_profile">Папка профиля браузера</string>
  <string name="doctor_check_browser_write_tools">Инструменты записи браузера включены</string>
  <string name="doctor_check_cache_size">Размер кэша приложения</string>
  <string name="doctor_check_compaction">Сжатие контекста</string>
  <string name="doctor_check_db_integrity">Проверка целостности БД</string>
  <string name="doctor_check_db_version">Версия схемы базы данных</string>
  <string name="doctor_check_default_assistant">Ассистент по умолчанию</string>
  <string name="doctor_check_dns">Разрешение DNS</string>
  <string name="doctor_check_enabled_tools">Включённые инструменты по всем ассистентам</string>
  <string name="doctor_check_files">Файлы</string>
  <string name="doctor_check_fine_location">Разрешение на точное местоположение</string>
  <string name="doctor_check_gallery_orphans">Изображения без файлов в галерее</string>
  <string name="doctor_check_granted_dirs">Доступные папки</string>
  <string name="doctor_check_litert_accel">Ускоритель LiteRT</string>
  <string name="doctor_check_litert_perf">Производительность LiteRT</string>
  <string name="doctor_check_litert_vision">Визуальный энкодер LiteRT</string>
  <string name="doctor_check_llamacpp_models">Модели llama.cpp</string>
  <string name="doctor_check_mcp_servers">MCP-серверы</string>
  <string name="doctor_check_nearby_wifi">Устройства WiFi поблизости</string>
  <string name="doctor_check_nfc">NFC</string>
  <string name="doctor_check_notif_listener">Прослушивание уведомлений</string>
  <string name="doctor_check_notif_listener_access">Доступ к прослушиванию уведомлений</string>
  <string name="doctor_check_notif_listener_bound">NotificationListener подключён</string>
  <string name="doctor_check_overlay">Показ поверх других приложений</string>
  <string name="doctor_check_post_notifications">Разрешение на уведомления</string>
  <string name="doctor_check_providers">Настроенные провайдеры LLM</string>
  <string name="doctor_check_runtime">Среда выполнения</string>
  <string name="doctor_check_scheduled_jobs">Задачи по расписанию</string>
  <string name="doctor_check_screen_automation">Автоматизация экрана</string>
  <string name="doctor_check_send_sms">Разрешение на отправку SMS</string>
  <string name="doctor_check_shizuku">Shizuku</string>
  <string name="doctor_check_shizuku_installed">Shizuku установлен</string>
  <string name="doctor_check_shizuku_perm">Разрешение Shizuku</string>
  <string name="doctor_check_shizuku_running">Служба Shizuku запущена</string>
  <string name="doctor_check_skills_installed">Установленные навыки</string>
  <string name="doctor_check_skills_seed">Состояние встроенного набора навыков</string>
  <string name="doctor_check_stranded_runs">Зависшие запуски задач по расписанию</string>
  <string name="doctor_check_subagent_profiles">Профили субагентов</string>
  <string name="doctor_check_termux">Termux</string>
  <string name="doctor_check_termux_installed">Termux установлен</string>
  <string name="doctor_check_termux_perm">Разрешение Termux RUN_COMMAND</string>
  <string name="doctor_check_tg_assistant_override">Переопределение ассистента для Telegram-бота</string>
  <string name="doctor_check_tg_bot">Telegram-бот</string>
  <string name="doctor_check_tg_fgs">Фоновая служба Telegram-бота</string>
  <string name="doctor_check_tg_proxy">Прокси Telegram-бота</string>
  <string name="doctor_check_tg_token">Токен Telegram-бота</string>
  <string name="doctor_check_workflows">Рабочие процессы</string>
  <string name="doctor_check_workspace">Рабочая область агента</string>
  <string name="doctor_check_write_settings">Изменение системных настроек</string>
  <string name="doctor_clipboard_label">Диагностический отчёт RikkaHub</string>
  <string name="doctor_could_not_open">Не удалось открыть: %1$s</string>
  <string name="doctor_detail_acc_alive">Объект службы жив — %1$s может работать.</string>
  <string name="doctor_detail_acc_bound_no_window">Служба подключена, но окно не возвращается. Вероятно, она работает со старой конфигурацией; выключите и снова включите службу специальных возможностей.</string>
  <string name="doctor_detail_acc_enabled_not_bound">Включено в настройках, но не подключено (Android завершил службу или она ещё не запустилась). Выключите и включите снова.</string>
  <string name="doctor_detail_acc_not_enabled">Не включено. Требуется для: %1$s.</string>
  <string name="doctor_detail_accel_cpu">CPU (переключатель «Try-GPU» выключен в Настройки -> Локальный LiteRT). Включите его, чтобы повторить попытку с GPU устройства при следующей загрузке.</string>
  <string name="doctor_detail_accel_cpu_2">Включите его, чтобы повторить попытку с GPU устройства при следующей загрузке.</string>
  <string name="doctor_detail_accel_cpu_fallback">CPU (запасной вариант: GPU-делегат не инициализировался на этом устройстве, вероятно, проблема MLDrift. Нажмите «Заново определить» в Настройки -> Локальный LiteRT, чтобы повторить со свежей проверкой.)</string>
  <string name="doctor_detail_accel_cpu_fallback_full">CPU (запасной вариант: GPU-делегат не инициализировался на этом устройстве, вероятно, проблема MLDrift. Нажмите «Заново определить» в Настройки -> Локальный LiteRT, чтобы повторить со свежей проверкой.)</string>
  <string name="doctor_detail_accel_cpu_full">CPU (переключатель «Try-GPU» выключен в Настройки -> Локальный LiteRT). Включите его, чтобы повторить попытку с GPU устройства при следующей загрузке.</string>
  <string name="doctor_detail_accel_gpu">GPU (OpenCL или OpenGL, выбирает внутренняя проверка LiteRT).</string>
  <string name="doctor_detail_accel_gpu_full">GPU (OpenCL или OpenGL, выбирает внутренняя проверка LiteRT).</string>
  <string name="doctor_detail_accel_nnapi">NNAPI.</string>
  <string name="doctor_detail_accel_not_probed">Пока не проверено. Ускоритель определяется при первой загрузке модели.</string>
  <string name="doctor_detail_accel_npu">NPU (делегат Qualcomm QNN).</string>
  <string name="doctor_detail_accel_npu_full">NPU (делегат Qualcomm QNN).</string>
  <string name="doctor_detail_accel_unknown">Метка бэкенда: %1$s</string>
  <string name="doctor_detail_android">API %1$d (%2$s) на %3$s %4$s</string>
  <string name="doctor_detail_app_build">RikkaHub-agent %1$s (%2$s) — debug=%3$s</string>
  <string name="doctor_detail_assistant_count">Настроено ассистентов: %1$d.</string>
  <string name="doctor_detail_backend_acc_bound">Служба специальных возможностей подключена.</string>
  <string name="doctor_detail_backend_acc_not_bound">Служба специальных возможностей НЕ подключена; любой инструмент жестов и чтения экрана не сработает.</string>
  <string name="doctor_detail_backend_launch_acc_available">Проверка на переднем плане доступна.</string>
  <string name="doctor_detail_backend_launch_no_acc">Работает, но без службы специальных возможностей результат запуска не гарантирован.</string>
  <string name="doctor_detail_backend_nl_not_granted">Доступ к прослушиванию не предоставлен; инструменты уведомлений не сработают.</string>
  <string name="doctor_detail_browser_fail">Папка профиля отсутствует или недоступна для записи; файлы cookie не сохранятся.</string>
  <string name="doctor_detail_browser_not_exist">Папки нет. Cookie и localStorage не сохранятся. Требуется для: Браузер.</string>
  <string name="doctor_detail_browser_not_writable">Папка есть, но запись недоступна. Требуется для: Браузер.</string>
  <string name="doctor_detail_browser_not_writable_generic">Папка есть, но запись недоступна.</string>
  <string name="doctor_detail_browser_ok">Папка профиля существует и доступна для записи.</string>
  <string name="doctor_detail_cache_clear_hint">Стоит очистить — больше 200 МБ.</string>
  <string name="doctor_detail_cache_normal">В пределах нормы.</string>
  <string name="doctor_detail_cache_size">Кэш занимает %1$s. Нажмите «Очистить кэш», чтобы освободить место.</string>
  <string name="doctor_detail_cache_using">Кэш занимает %1$s. </string>
  <string name="doctor_detail_compaction_disabled">Выключено. Сжатие выполнялось хотя бы раз в диалогах: %1$d.</string>
  <string name="doctor_detail_compaction_enabled_count">Включено, порог %1$s. Сжато диалогов: %2$d.</string>
  <string name="doctor_detail_compaction_enabled_zero">Включено, порог %1$s. Пока сжато диалогов: 0, ничего делать не нужно.</string>
  <string name="doctor_detail_db_integrity_ok">PRAGMA integrity_check вернул ok.</string>
  <string name="doctor_detail_db_integrity_result">Проверка целостности вернула: %1$s</string>
  <string name="doctor_detail_db_integrity_timeout">Проверка целостности не уложилась во время или завершилась ошибкой.</string>
  <string name="doctor_detail_db_version_fail">Не удалось прочитать версию БД — возможно, Room не смог открыть базу данных.</string>
  <string name="doctor_detail_db_version_ok">v%1$d — миграции завершены, схема согласована.</string>
  <string name="doctor_detail_default_assistant">«%1$s» (id: %2$s…). Используется для новых чатов, задач по расписанию и Telegram, если переопределение не задано.</string>
  <string name="doctor_detail_default_assistant_2">«%1$s» (id: %2$s…). Используется для новых чатов, задач по расписанию и Telegram, если переопределение не задано.</string>
  <string name="doctor_detail_default_assistant_suffix">Используется для новых чатов, задач по расписанию и Telegram, если переопределение не задано.</string>
  <string name="doctor_detail_dns_fail">Разрешение DNS не удалось или истекло время. NetworkChangeMonitor сбрасывает пул OkHttp при смене сети — если статус остаётся красным, проверьте подключение.</string>
  <string name="doctor_detail_dns_ok">dns.google разрешился за 2,5 с.</string>
  <string name="doctor_detail_files_ok">Файловые инструменты получают доступ к любому пути.</string>
  <string name="doctor_detail_files_restricted">Доступ ко всем файлам не предоставлен; файловые инструменты ограничены собственным хранилищем.</string>
  <string name="doctor_detail_granted">Предоставлено.</string>
  <string name="doctor_detail_heap">Куча: свободно %1$d МБ из %2$d МБ (максимум %3$d МБ)</string>
  <string name="doctor_detail_images_all_ok">Записей сгенерированных изображений: %1$d, все подкреплены файлом на диске.</string>
  <string name="doctor_detail_images_orphan">%1$d из %2$d записей сгенерированных изображений указывают на файл, которого больше нет на диске.</string>
  <string name="doctor_detail_kb_installed_not_enabled">Установлена, но не включена в списке системных клавиатур.</string>
  <string name="doctor_detail_kb_not_installed">agent-keyboard не установлена.</string>
  <string name="doctor_detail_kb_ok">Установлена и включена как IME.</string>
  <string name="doctor_detail_llamacpp_missing">%1$d из %2$d установленных моделей llama.cpp отсутствуют на диске: %3$s. Файл могли переместить, удалить или том хранилища отмонтирован.</string>
  <string name="doctor_detail_mcp_not_connected">Включено, но нет подключения: %1$s.</string>
  <string name="doctor_detail_model_rates">Последние известные скорости по моделям (оценка по символам, точность ~10%% для английского текста):</string>
  <string name="doctor_detail_model_rates_full">Последние известные скорости по моделям (оценка по символам, точность ~10%% для английского текста):</string>
  <string name="doctor_detail_model_rates_row">%1$s: prefill %2$.1f tok/s, decode %3$.1f tok/s%4$s</string>
  <string name="doctor_detail_mtp_on">, MTP включён</string>
  <string name="doctor_detail_nfc_no_hardware">На устройстве нет аппаратного NFC.</string>
  <string name="doctor_detail_nfc_off_needed_by">NFC выключен в системных настройках. Требуется для: %1$s</string>
  <string name="doctor_detail_nfc_off_needed_by_2">NFC выключен в системных настройках. Требуется для: %1$s</string>
  <string name="doctor_detail_nfc_off_needed_by_3">NFC выключен в системных настройках. Требуется для: %1$s.</string>
  <string name="doctor_detail_nfc_off_not_required">NFC выключен в системных настройках. Не требуется ни одному включённому инструменту.</string>
  <string name="doctor_detail_nfc_ok">NFC-модуль есть и включён.</string>
  <string name="doctor_detail_nl_bound">Прослушиватель подключён — %1$s может работать.</string>
  <string name="doctor_detail_nl_granted">Доступ к прослушиванию предоставлен.</string>
  <string name="doctor_detail_nl_granted_not_bound">Предоставлено, но сейчас не подключено. Выключите и включите в настройках.</string>
  <string name="doctor_detail_nl_not_granted">Не предоставлено. Требуется для: %1$s.</string>
  <string name="doctor_detail_no_assistants">Ассистенты не настроены — приложение не сможет начать диалог.</string>
  <string name="doctor_detail_no_llama_models">Модели llama.cpp не установлены.</string>
  <string name="doctor_detail_no_mcp_servers">MCP-серверы не настроены.</string>
  <string name="doctor_detail_no_subagents">Профили субагентов не настроены.</string>
  <string name="doctor_detail_not_required_tool">Не требуется ни одному включённому инструменту.</string>
  <string name="doctor_detail_perm_accessibility_granted">Включено в системных настройках.</string>
  <string name="doctor_detail_perm_accessibility_missing">Не включено. Инструменты take_screenshot, swipe, scroll, click_at и жестов работать не будут.</string>
  <string name="doctor_detail_perm_battery_granted">Приложение в белом списке — фоновые службы работают стабильно.</string>
  <string name="doctor_detail_perm_battery_missing">Doze может завершить Telegram-бот, задачи по расписанию и рабочие процессы.</string>
  <string name="doctor_detail_perm_bluetooth_granted">Предоставлено.</string>
  <string name="doctor_detail_perm_bluetooth_missing">Триггеры Bluetooth в рабочих процессах не смогут читать состояние подключённых устройств.</string>
  <string name="doctor_detail_perm_brightness_granted">Предоставлено.</string>
  <string name="doctor_detail_perm_brightness_missing">Без него set_brightness не может менять яркость экрана.</string>
  <string name="doctor_detail_perm_files_granted">Предоставлено — инструменты file_read / file_write получают доступ к любому пути.</string>
  <string name="doctor_detail_perm_files_missing">Не предоставлено. Файловые инструменты ограничены собственным хранилищем.</string>
  <string name="doctor_detail_perm_geofence_granted">Предоставлено.</string>
  <string name="doctor_detail_perm_geofence_missing">Триггеры геозон в рабочих процессах не сработают, когда приложение закрыто.</string>
  <string name="doctor_detail_perm_location_granted">Предоставлено.</string>
  <string name="doctor_detail_perm_location_missing">Нужно для триггеров геозон и чтения SSID WiFi на Android 10+.</string>
  <string name="doctor_detail_perm_needed_by">%1$s Требуется для: %2$s.</string>
  <string name="doctor_detail_perm_needed_by_2">%1$s Требуется для: %2$s.</string>
  <string name="doctor_detail_perm_notifications_granted">Предоставлено — прослушиватель может читать уведомления.</string>
  <string name="doctor_detail_perm_notifications_missing">Не предоставлено. Триггер notification_received и инструменты уведомлений работать не будут.</string>
  <string name="doctor_detail_perm_overlay_granted">Предоставлено.</string>
  <string name="doctor_detail_perm_overlay_missing">Оверлей «агент работает» не покажется во время автоматизации экрана.</string>
  <string name="doctor_detail_perm_sms_granted">Предоставлено.</string>
  <string name="doctor_detail_perm_sms_missing">Инструменту send_sms это нужно для отправки сообщений.</string>
  <string name="doctor_detail_perm_wifi_granted">Предоставлено.</string>
  <string name="doctor_detail_perm_wifi_missing">Без него на Android 13+ сканирование и сведения WiFi могут быть ограничены.</string>
  <string name="doctor_detail_probe_failed">Проверка не удалась: %1$s: %2$s</string>
  <string name="doctor_detail_providers_count">Настроено провайдеров %1$d из %2$d (задан ключ API, включён AICore или загружена локальная модель).</string>
  <string name="doctor_detail_shizuku_binder_alive">Binder активен.</string>
  <string name="doctor_detail_shizuku_binder_not_alive">Binder неактивен, запустите службу Shizuku. Требуется для: %1$s.</string>
  <string name="doctor_detail_shizuku_cant_check">Не удаётся проверить: Shizuku не установлен.</string>
  <string name="doctor_detail_shizuku_granted">Предоставлено.</string>
  <string name="doctor_detail_shizuku_no_permission">Shizuku запущен, но разрешение не предоставлено.</string>
  <string name="doctor_detail_shizuku_not_applicable">Пока неприменимо, Shizuku не запущен.</string>
  <string name="doctor_detail_shizuku_not_granted_needed">Не предоставлено. Требуется для: %1$s.</string>
  <string name="doctor_detail_shizuku_not_installed">Shizuku не установлен.</string>
  <string name="doctor_detail_shizuku_not_installed_needed">Не установлен. Требуется для: %1$s.</string>
  <string name="doctor_detail_shizuku_not_running">Shizuku установлен, но не запущен.</string>
  <string name="doctor_detail_shizuku_present">Shizuku (или аналогичный провайдер binder, например Sui) присутствует.</string>
  <string name="doctor_detail_shizuku_ready">Shizuku готов.</string>
  <string name="doctor_detail_skills_count">Установлено %1$d (встроенных %2$d, добавленных пользователем %3$d).</string>
  <string name="doctor_detail_skills_seed_ok">Маркеры встроенного набора навыков совпадают с поставляемыми файлами.</string>
  <string name="doctor_detail_skills_seed_stale">Маркер устарел для: %1$s. Обычно набор пересоздаётся автоматически при следующем запуске.</string>
  <string name="doctor_detail_storage_grants">Предоставлено папок (%1$d): %2$s.</string>
  <string name="doctor_detail_storage_grants_2">Предоставлено папок (%1$d): %2$s.</string>
  <string name="doctor_detail_storage_no_grants">Папки пока не предоставлены. Вызовите grant_directory_access, чтобы добавить.</string>
  <string name="doctor_detail_storage_not_enabled">Инструмент внешнего хранилища не включён. Не требуется.</string>
  <string name="doctor_detail_subagents_broken">Настроено профилей: %1$d. %2$d ссылаются на модель, которая больше не соответствует чат-модели включённого провайдера: %3$s.</string>
  <string name="doctor_detail_subagents_broken_2">Настроено профилей: %1$d. %2$d ссылаются на модель, которая больше не соответствует чат-модели включённого провайдера: %3$s.</string>
  <string name="doctor_detail_subagents_ok">Настроено профилей: %1$d, все ссылаются на существующую чат-модель.</string>
  <string name="doctor_detail_termux_installed">Termux установлен.</string>
  <string name="doctor_detail_termux_installed_2">com.termux установлен на этом устройстве.</string>
  <string name="doctor_detail_termux_not_installed">Termux не установлен; команды оболочки не сработают.</string>
  <string name="doctor_detail_termux_not_installed_2">Termux не установлен. Требуется для: %1$s.</string>
  <string name="doctor_detail_termux_run_command_granted">Предоставлено — RikkaHub может отправлять команды оболочки в Termux.</string>
  <string name="doctor_detail_termux_run_command_not_granted">Не предоставлено. Переключите строку Termux в разделе «Локальные инструменты» туда-обратно, чтобы увидеть диалог после предоставления.</string>
  <string name="doctor_detail_tg_assistant_missing">Переопределение ассистента для Telegram задано (id: %1$s…), но подходящий ассистент не найден. Сообщения пойдут к глобальному ассистенту по умолчанию.</string>
  <string name="doctor_detail_tg_assistant_missing_2">Переопределение ассистента для Telegram задано (id: %1$s…), но подходящий ассистент не найден. Сообщения пойдут к глобальному ассистенту по умолчанию.</string>
  <string name="doctor_detail_tg_assistant_override">Входящие сообщения Telegram идут в «%1$s» (id: %2$s…) — в обход глобального значения по умолчанию.</string>
  <string name="doctor_detail_tg_assistant_override_2">Входящие сообщения Telegram идут в «%1$s» (id: %2$s…) — в обход глобального значения по умолчанию.</string>
  <string name="doctor_detail_tg_disabled">Выключено — это нормально, если вы не пользуетесь Telegram.</string>
  <string name="doctor_detail_tg_no_proxy">Не настроен, подключение к Telegram напрямую.</string>
  <string name="doctor_detail_tg_proxy">Прокси %1$s — %2$s:%3$s.</string>
  <string name="doctor_detail_tg_proxy_configured">Прокси %1$s — %2$s:%3$s.</string>
  <string name="doctor_detail_tg_running">Служба запущена.</string>
  <string name="doctor_detail_tg_stopped">Служба остановлена. Сообщения Telegram не доходят до ассистента. Сторож повторит попытку при следующей проверке через 30 минут.</string>
  <string name="doctor_detail_tg_token_missing">Telegram-бот включён, но токен не задан — служба не запустится.</string>
  <string name="doctor_detail_tg_token_ok">Токен настроен (%1$d симв., скрыт).</string>
  <string name="doctor_detail_toolgroup_relies_on"> Опирается на: %1$s.</string>
  <string name="doctor_detail_tools_count">Всего %1$d, включено %2$d.</string>
  <string name="doctor_detail_tools_disabled_all">Выключено у всех ассистентов.</string>
  <string name="doctor_detail_tools_enabled_count">Включено у %1$d из %2$d ассистентов.</string>
  <string name="doctor_detail_tools_enabled_for">Включено для: %1$s.</string>
  <string name="doctor_detail_vision_unavailable">Визуальный энкодер недоступен на этом устройстве для: %1$s. Эти мультимодальные модели работают только с текстом — чат работает, изображения нет. Часто исправляется обновлением LiteRT-LM SDK.</string>
  <string name="doctor_detail_vision_unavailable_full">Визуальный энкодер недоступен на этом устройстве для: %1$s. Эти мультимодальные модели работают только с текстом — чат работает, изображения нет. Часто исправляется обновлением LiteRT-LM SDK.</string>
  <string name="doctor_detail_worker_clean">Нет. Воркер завершал все запуски без ошибок.</string>
  <string name="doctor_detail_worker_stranded">Запусков, начавшихся более 30 минут назад и не отчитавшихся: %1$d. Вероятно, процесс был убит посреди работы.</string>
  <string name="doctor_detail_worker_stranded_2">Запусков, начавшихся более 30 минут назад и не отчитавшихся: %1$d. Вероятно, процесс был убит посреди работы.</string>
  <string name="doctor_fix_browser_created">Создано: %1$s.</string>
  <string name="doctor_fix_browser_created_2">Создано: %1$s.</string>
  <string name="doctor_fix_browser_created_not_writable">Папка создана, но запись всё ещё недоступна — проверьте разрешение на хранилище.</string>
  <string name="doctor_fix_browser_mkdirs_failed">mkdirs() вернул false; возможно, хранилище доступно только для чтения.</string>
  <string name="doctor_fix_browser_mkdirs_failed_2">mkdirs() вернул false; возможно, хранилище доступно только для чтения.</string>
  <string name="doctor_fix_browser_not_writable_2">Папка создана, но запись всё ещё недоступна — проверьте разрешение на хранилище.</string>
  <string name="doctor_fix_cache_freed">Освобождено: %1$s.</string>
  <string name="doctor_fix_clear_cache">Очистить кэш</string>
  <string name="doctor_fix_create_dir">Создать папку</string>
  <string name="doctor_fix_db_rebuilt">Пересобрано message_fts из диалогов: %1$d.</string>
  <string name="doctor_fix_db_repair_failed">Исправление не удалось: %1$s: %2$s</string>
  <string name="doctor_fix_open_assistants">Открыть ассистентов</string>
  <string name="doctor_fix_open_keyboard_settings">Открыть настройки клавиатуры</string>
  <string name="doctor_fix_open_litert">Открыть локальный LiteRT</string>
  <string name="doctor_fix_open_llamacpp">Открыть локальный llama.cpp</string>
  <string name="doctor_fix_open_local_litert">Открыть локальный LiteRT</string>
  <string name="doctor_fix_open_local_llama">Открыть локальный llama.cpp</string>
  <string name="doctor_fix_open_mcp">Открыть MCP-серверы</string>
  <string name="doctor_fix_open_nfc">Открыть настройки NFC</string>
  <string name="doctor_fix_open_permissions">Открыть разрешения приложения</string>
  <string name="doctor_fix_open_providers">Открыть провайдеров</string>
  <string name="doctor_fix_open_scheduled_jobs">Открыть задачи по расписанию</string>
  <string name="doctor_fix_open_settings">Открыть настройки</string>
  <string name="doctor_fix_open_shizuku">Открыть настройки Shizuku</string>
  <string name="doctor_fix_open_skills">Открыть навыки</string>
  <string name="doctor_fix_open_subagents">Открыть субагентов</string>
  <string name="doctor_fix_open_telegram">Открыть настройки Telegram</string>
  <string name="doctor_fix_open_workflows">Открыть рабочие процессы</string>
  <string name="doctor_fix_rebuild_index">Пересоздать индекс поиска</string>
  <string name="doctor_fix_request_whitelist">Запросить белый список</string>
  <string name="doctor_pill_failures">Ошибки</string>
  <string name="doctor_pill_info">Сведения</string>
  <string name="doctor_pill_ok">OK</string>
  <string name="doctor_pill_warnings">Предупреждения</string>
  <string name="doctor_relies_on_acc_overlay">служба специальных возможностей (обязательно), разрешение на оверлей (необязательный баннер)</string>
  <string name="doctor_relies_on_all_files">доступ ко всем файлам на Android 11+, чтобы добраться до произвольных путей</string>
  <string name="doctor_relies_on_browser_profile">папка профиля с правом записи для сохранения cookie и localStorage</string>
  <string name="doctor_relies_on_keyboard">приложение agent-keyboard, подписанное тем же ключом, установленное и включённое как IME</string>
  <string name="doctor_relies_on_launch">ничего (автономно); служба специальных возможностей используется только для проверки выхода приложения на передний план, если она включена</string>
  <string name="doctor_relies_on_notification_listener">доступ к прослушиванию уведомлений, предоставленный в системных настройках</string>
  <string name="doctor_relies_on_shizuku">Shizuku (или Sui) установлен, запущен, разрешение предоставлено</string>
  <string name="doctor_relies_on_termux">установленное приложение Termux с разрешением RUN_COMMAND</string>
  <string name="doctor_unnamed">Без имени</string>
  <string name="doctor_unnamed_paren">(без имени)</string>
  <string name="gemini_accounts_count">Аккаунты (%1$d)</string>
  <string name="gemini_ban_warning_body">Провайдер входит в систему с собственными OAuth-реквизитами Antigravity и обращается к приватному эндпоинту Google из приложения, которое Google не выпускал. Условия Google позволяют приостанавливать или удалять аккаунты за доступ к их сервисам через неодобренных клиентов, и обжаловать это здесь негде. Используйте одноразовый аккаунт Google, который не жалко потерять, — ни в коем случае не тот, что привязан к вашей почте, фото, покупкам или работе.</string>
  <string name="gemini_ban_warning_title">Ваш аккаунт Google могут заблокировать</string>
  <string name="gemini_check_status">Проверить статус</string>
  <string name="gemini_daily_limit">Дневной лимит</string>
  <string name="gemini_enable">Включить OAuth Gemini</string>
  <string name="gemini_no_accounts">Ни один аккаунт Google не подключён.</string>
  <string name="gemini_oauth_ports_unavailable">Не удалось начать вход через Google: локальный порт для ответа занят. Закройте приложение, которое его использует, и попробуйте снова.</string>
  <string name="gemini_oauth_success">Вход через Google выполнен</string>
  <string name="gemini_percent_remaining">Осталось %1$d%%</string>
  <string name="gemini_project_id">Облачный проект: %1$s</string>
  <string name="gemini_provider_description">Вход через аккаунт Google и генерация через Google Cloud Code Assist — тот же бэкенд, что использует Antigravity. API-ключ не нужен.</string>
  <string name="gemini_provider_short_description">Вход через аккаунт Google — сначала прочитайте предупреждение о блокировке</string>
  <string name="gemini_reauthenticate">Войти заново</string>
  <string name="gemini_refresh">Обновить</string>
  <string name="gemini_refresh_failed">Не удалось обновить аккаунт</string>
  <string name="gemini_remove">Удалить</string>
  <string name="gemini_remove_account_message">Чтобы снова пользоваться этим аккаунтом, придётся войти заново.</string>
  <string name="gemini_remove_account_title">Удалить аккаунт Google?</string>
  <string name="gemini_resets_at">Сброс %1$s</string>
  <string name="gemini_round_robin_description">Использовать включённые аккаунты по очереди.</string>
  <string name="gemini_sign_in">Войти через Google</string>
  <string name="gemini_sign_in_required">Сначала войдите хотя бы в один аккаунт Google.</string>
  <string name="gemini_token_available">Токен доступен</string>
  <string name="gemini_token_expired">Токен истёк</string>
  <string name="gemini_token_not_checked">Статус токена не проверен</string>
  <string name="gemini_token_unavailable">Токен недоступен</string>
  <string name="gemini_weekly_limit">Недельный лимит</string>
  <string name="grok_accounts_count">Аккаунты (%1$d)</string>
  <string name="grok_check_status">Проверить статус</string>
  <string name="grok_enable">Включить Grok</string>
  <string name="grok_enter_code_prompt">Подтвердите вход в браузере. Если код не подставился, введите:</string>
  <string name="grok_no_accounts">Ни один аккаунт Grok не подключён.</string>
  <string name="grok_oauth_success">Вход через xAI выполнен</string>
  <string name="grok_on_demand_cap">Оплата по факту: лимит %1$s</string>
  <string name="grok_on_demand_disabled">Оплата по факту: выключена</string>
  <string name="grok_percent_remaining">Осталось %1$d%%</string>
  <string name="grok_plan">Тариф: %1$s</string>
  <string name="grok_provider_description">Использует вашу подписку xAI Grok (SuperGrok или X Premium+) через вход по устройству OAuth и xAI Responses API. Нужна активная подписка; API-ключ не требуется.</string>
  <string name="grok_reauthenticate">Войти заново</string>
  <string name="grok_refresh">Обновить</string>
  <string name="grok_refresh_failed">Не удалось обновить аккаунт</string>
  <string name="grok_remove">Удалить</string>
  <string name="grok_remove_account_message">Чтобы снова пользоваться этим аккаунтом, придётся войти заново.</string>
  <string name="grok_remove_account_title">Удалить аккаунт Grok?</string>
  <string name="grok_resets_at">Сброс %1$s</string>
  <string name="grok_round_robin_description">Использовать включённые аккаунты по очереди.</string>
  <string name="grok_sign_in">Войти через xAI</string>
  <string name="grok_sign_in_required">Сначала войдите хотя бы в один доступный аккаунт.</string>
  <string name="grok_token_available">Токен доступен</string>
  <string name="grok_token_expired">Токен истёк</string>
  <string name="grok_token_not_checked">Статус токена не проверен</string>
  <string name="grok_token_unavailable">Токен недоступен</string>
  <string name="grok_weekly_limit">Недельный лимит</string>
  <string name="imggen_page_image_missing">Файл изображения отсутствует — возможно, он не был восстановлен из резервной копии</string>
  <string name="language_arabic">🇸🇦 Арабский</string>
  <string name="language_persian">🇮🇷 Персидский</string>
  <string name="language_urdu">🇵🇰 Урду</string>
  <string name="local_llm_catalog_tag_tools">Инструменты</string>
  <string name="local_llm_hf_back_to_results">Назад к результатам поиска</string>
  <string name="local_llm_hf_downloads_format">Загрузок: %1$d</string>
  <string name="local_llm_hf_file_size_gb_format">%1$.2f ГБ</string>
  <string name="local_llm_hf_files_error_format">Не удалось получить список файлов: %1$s</string>
  <string name="local_llm_hf_loading_files">Загрузка файлов…</string>
  <string name="local_llm_hf_no_gguf_files">В этом репозитории нет файлов .gguf</string>
  <string name="local_llm_hf_requires_access">Этот репозиторий закрыт или приватный. Для него нужен токен доступа, а приложение это не поддерживает. Выберите публичный репозиторий.</string>
  <string name="local_llm_hf_search_action">Найти</string>
  <string name="local_llm_hf_search_failed_format">Поиск не удался: %1$s</string>
  <string name="local_llm_hf_search_no_results">Репозитории GGUF не найдены</string>
  <string name="local_llm_hf_search_placeholder">Название модели, например Qwen3</string>
  <string name="local_llm_hf_search_title">Поиск на HuggingFace</string>
  <string name="local_llm_llamacpp_catalog_subtitle">Отобранные модели GGUF с шаблоном чата для вызова инструментов. Выберите одну для установки в одно нажатие.</string>
  <string name="local_llm_llamacpp_catalog_title">Доступные модели</string>
  <string name="local_llm_llamacpp_import_action">Установить уже скачанный GGUF</string>
  <string name="local_llm_perf_telemetry_format">Префилл %1$.1f ток/с · Декод %2$.1f ток/с</string>
  <string name="local_llm_spec_decoding_engaged_short">MTP вкл.</string>
  <string name="local_llm_vision_retry">Повторить с изображением</string>
  <string name="local_llm_vision_unavailable_caption">Зрение на этом устройстве недоступно — работаем только с текстом</string>
  <string name="perm_desc_accessibility">Нужно для tap, swipe, click_node, screenshot, read_window_tree, set_text и других инструментов управления интерфейсом.</string>
  <string name="perm_desc_auto">Выдаётся автоматически при установке (действий пользователя не требуется).</string>
  <string name="perm_desc_battery">Не даёт службе Telegram-бота засыпать при выключенном экране.</string>
  <string name="perm_desc_call_log">Используется list_call_log.</string>
  <string name="perm_desc_camera">Используется take_photo для съёмки фото.</string>
  <string name="perm_desc_coarse_location">Запасной вариант примерного местоположения для get_location.</string>
  <string name="perm_desc_contacts">Используется search_contacts и list_contacts.</string>
  <string name="perm_desc_custom">Особое разрешение. Приложение-владелец может быть ещё не установлено.</string>
  <string name="perm_desc_dnd">Позволяет агенту менять режим звонка и громкость отдельных потоков.</string>
  <string name="perm_desc_fine_location">Используется get_location и get_wifi_info.</string>
  <string name="perm_desc_microphone">Используется record_audio и speech_to_text.</string>
  <string name="perm_desc_notification_listener">Позволяет агенту читать входящие уведомления и автоматически пересылать приложения из белого списка в Telegram.</string>
  <string name="perm_desc_overlay">Позволяет RikkaHub показывать поверх экрана плашку «агент работает», пока выполняется автоматизация.</string>
  <string name="perm_desc_phone_state">Используется get_telephony_info (оператор SIM, сигнал).</string>
  <string name="perm_desc_post_notifications">Нужно, чтобы показывались уведомления службы бота, TTS и прогресса.</string>
  <string name="perm_desc_runtime_default">Разрешение, которое требуется одному или нескольким включённым инструментам.</string>
  <string name="perm_desc_send_sms">Используется send_sms для программной отправки сообщений.</string>
  <string name="perm_desc_sms">Используется list_sms_inbox и search_sms.</string>
  <string name="perm_desc_termux_run">Позволяет RikkaHub запускать команды в Termux для инструмента termux_run_command.</string>
  <string name="perm_desc_write_settings">Позволяет агенту менять яркость через set_brightness.</string>
  <string name="perm_label_accessibility">Автоматизация экрана (Специальные возможности)</string>
  <string name="perm_label_battery">Игнорирование оптимизации батареи</string>
  <string name="perm_label_call_log">Журнал вызовов</string>
  <string name="perm_label_camera">Камера</string>
  <string name="perm_label_coarse_location">Примерное местоположение</string>
  <string name="perm_label_contacts">Контакты</string>
  <string name="perm_label_dnd">Доступ к режиму «Не беспокоить»</string>
  <string name="perm_label_fine_location">Точное местоположение</string>
  <string name="perm_label_microphone">Микрофон</string>
  <string name="perm_label_notification_listener">Доступ к уведомлениям</string>
  <string name="perm_label_overlay">Поверх других приложений</string>
  <string name="perm_label_phone_state">Состояние телефона</string>
  <string name="perm_label_post_notifications">Отправка уведомлений</string>
  <string name="perm_label_send_sms">Отправка SMS</string>
  <string name="perm_label_sms">SMS</string>
  <string name="perm_label_termux_run">Termux RUN_COMMAND</string>
  <string name="perm_label_write_settings">Изменение системных настроек</string>
  <string name="setting_browser_per_tool_timeout_desc">Жёсткий лимит времени на один вызов инструмента браузера. От 10 с до 10 мин.</string>
  <string name="setting_browser_per_tool_timeout_unit">секунды</string>
  <string name="setting_browser_single_task_timeout_desc">Жёсткий лимит на одну задачу браузера под управлением ИИ, чтобы циклы не уходили в бесконечность. От 1 до 60 минут.</string>
  <string name="setting_browser_single_task_timeout_unit">минуты</string>
  <string name="setting_page_search_web_fetch_tools_desc">Разрешить ассистенту самому загружать и читать содержимое веб-страниц. Включено по умолчанию; отключите, чтобы использовать только настроенный провайдер поиска.</string>
  <string name="setting_page_search_web_fetch_tools_title">Загрузка и разбор веб-страниц</string>
  <string name="setting_page_shizuku">Shizuku</string>
  <string name="setting_page_shizuku_desc">Выдача разрешения и проверка состояния для команд оболочки через Shizuku.</string>
  <string name="setting_page_sub_agents">Профили субагентов</string>
  <string name="setting_page_sub_agents_desc">Именованные пресеты модели и системного промпта, в которые subagent_dispatch может отправлять задачи по имени.</string>
  <string name="setting_page_telegram_proxy_enabled">Прокси</string>
  <string name="setting_page_telegram_proxy_enabled_desc">Пропускать собственные сетевые запросы бота через прокси. Чтобы изменить, бот нужно остановить.</string>
  <string name="setting_page_telegram_proxy_host">Хост прокси</string>
  <string name="setting_page_telegram_proxy_password">Пароль прокси</string>
  <string name="setting_page_telegram_proxy_port">Порт прокси</string>
  <string name="setting_page_telegram_proxy_type">Тип прокси</string>
  <string name="setting_page_telegram_proxy_type_desc">SOCKS5 не поддерживает аутентификацию, поэтому логин и пароль ниже применяются только к HTTP.</string>
  <string name="setting_page_telegram_proxy_username">Имя пользователя прокси</string>
  <string name="setting_page_termux">Termux</string>
  <string name="setting_page_termux_desc">Команды оболочки, тайм-ауты и интеграция с Termux.</string>
  <string name="setting_shizuku_help_body">Установите Shizuku со страницы релизов на GitHub, затем запустите его службу: из приложения Shizuku на устройстве с root или через сопряжение по беспроводной отладке на Android 11+ (Параметры разработчика → Беспроводная отладка → Сопряжение с устройством по коду, затем выполните команду запуска, которую покажет Shizuku). Когда служба заработает, нажмите «Разрешение» выше, чтобы дать RikkaHub доступ.</string>
  <string name="setting_shizuku_help_title">Настройка Shizuku</string>
  <string name="setting_shizuku_section_help">Помощь в настройке</string>
  <string name="setting_shizuku_section_status">Состояние</string>
  <string name="setting_shizuku_status_app">Приложение Shizuku</string>
  <string name="setting_shizuku_status_app_installed">Установлено, нажмите, чтобы открыть</string>
  <string name="setting_shizuku_status_app_missing">Не установлено, нажмите, чтобы скачать</string>
  <string name="setting_shizuku_status_permission">Разрешение</string>
  <string name="setting_shizuku_status_permission_granted">Выдано, нажмите, чтобы запросить снова</string>
  <string name="setting_shizuku_status_permission_missing">Не выдано, нажмите, чтобы запросить</string>
  <string name="setting_shizuku_status_service">Служба Shizuku</string>
  <string name="setting_shizuku_status_service_not_running">Не работает — запустите в приложении Shizuku</string>
  <string name="setting_shizuku_status_service_running">Работает</string>
  <string name="setting_shizuku_title">Shizuku</string>
  <string name="setting_shizuku_toast_permission_denied">В разрешении отказано</string>
  <string name="setting_shizuku_toast_permission_granted">Разрешение выдано</string>
  <string name="setting_shizuku_toast_service_not_running">Служба Shizuku не запущена</string>
  <string name="setting_sub_agents_page_add">Добавить профиль</string>
  <string name="setting_sub_agents_page_cancel">Отмена</string>
  <string name="setting_sub_agents_page_confirm">Сохранить</string>
  <string name="setting_sub_agents_page_delete">Удалить</string>
  <string name="setting_sub_agents_page_description">Описание</string>
  <string name="setting_sub_agents_page_description_hint">Показывается модели, чтобы она решала, когда обращаться к этому профилю.</string>
  <string name="setting_sub_agents_page_disabled">Отключено</string>
  <string name="setting_sub_agents_page_edit">Изменить</string>
  <string name="setting_sub_agents_page_edit_title">Редактировать профиль</string>
  <string name="setting_sub_agents_page_empty">Профилей субагентов пока нет</string>
  <string name="setting_sub_agents_page_empty_hint">Добавьте профиль, чтобы ассистент мог отправлять в него субагента по имени.</string>
  <string name="setting_sub_agents_page_enabled">Включено</string>
  <string name="setting_sub_agents_page_model">Модель</string>
  <string name="setting_sub_agents_page_model_desc">Не задавайте, чтобы наследовать модель родительского ассистента.</string>
  <string name="setting_sub_agents_page_name">Имя</string>
  <string name="setting_sub_agents_page_name_duplicate">Это имя уже занято другим профилем. Субагенты выбираются по имени, поэтому имена должны быть уникальными.</string>
  <string name="setting_sub_agents_page_system_prompt">Системный промпт</string>
  <string name="setting_sub_agents_page_system_prompt_hint">Добавляется в начало задачи субагента, когда он отправляется в этот профиль.</string>
  <string name="setting_sub_agents_page_title">Профили субагентов</string>
  <string name="setting_sub_agents_page_unnamed">Профиль без имени</string>
  <string name="setting_termux_apt_wrap">Запускать apt/dpkg без интерактива</string>
  <string name="setting_termux_apt_wrap_desc">Добавлять DEBIAN_FRONTEND=noninteractive, чтобы apt не зависал на интерактивных вопросах.</string>
  <string name="setting_termux_command_timeout">Тайм-аут команды по умолчанию</string>
  <string name="setting_termux_command_timeout_desc">Сколько ждать вывода фоновой команды оболочки. От 5 до 600 секунд.</string>
  <string name="setting_termux_help_allow_external_apps_body">В Termux выполните:\n\n  mkdir -p ~/.termux\n  echo \'allow-external-apps=true\' >> ~/.termux/termux.properties\n\nЗатем принудительно остановите Termux через «Информацию о приложении» Android и откройте заново. После этого нажмите строку проверки выше, чтобы убедиться, что связь работает.</string>
  <string name="setting_termux_help_allow_external_apps_title">Как включить allow-external-apps</string>
  <string name="setting_termux_max_stderr">Лимит захвата stderr</string>
  <string name="setting_termux_max_stderr_desc">Максимум байт stderr, передаваемых ИИ за одну команду. От 500 до 16 000.</string>
  <string name="setting_termux_max_stdout">Лимит захвата stdout</string>
  <string name="setting_termux_max_stdout_desc">Максимум байт stdout, передаваемых ИИ за одну команду. От 1 000 до 64 000.</string>
  <string name="setting_termux_max_tool_steps">Шагов инструментов за ход</string>
  <string name="setting_termux_max_tool_steps_desc">Сколько вызовов инструментов может выполнить один ответ до принудительной остановки. Увеличьте это для долгой установки или сборки. От 1 до 500; лимит времени на ход при этом действует.</string>
  <string name="setting_termux_section_defaults">Значения по умолчанию и лимиты</string>
  <string name="setting_termux_section_help">Помощь в настройке</string>
  <string name="setting_termux_section_status">Состояние</string>
  <string name="setting_termux_section_timeouts">Тайм-ауты</string>
  <string name="setting_termux_status_app">Приложение Termux</string>
  <string name="setting_termux_status_app_installed">Установлено — нажмите, чтобы открыть</string>
  <string name="setting_termux_status_app_missing">Не установлено — нажмите, чтобы скачать</string>
  <string name="setting_termux_status_open">Открыть Termux</string>
  <string name="setting_termux_status_open_desc">Запустить приложение Termux</string>
  <string name="setting_termux_status_permission">Разрешение RUN_COMMAND</string>
  <string name="setting_termux_status_permission_granted">Выдано — нажмите, чтобы запросить снова</string>
  <string name="setting_termux_status_permission_missing">Не выдано — нажмите, чтобы запросить</string>
  <string name="setting_termux_status_verify">allow-external-apps</string>
  <string name="setting_termux_status_verify_ok">Проверено, всё работает</string>
  <string name="setting_termux_status_verify_unknown">Ещё не проверено — нажмите, чтобы выполнить проверку</string>
  <string name="setting_termux_title">Termux</string>
  <string name="setting_termux_toast_permission_granted">Разрешение выдано</string>
  <string name="setting_termux_turn_budget">Бюджет времени на один ход (все инструменты)</string>
  <string name="setting_termux_turn_budget_desc">Жёсткий лимит общего времени, которое один ход пользователя может потратить на выполнение инструментов. От 1 до 60 минут.</string>
  <string name="setting_termux_unit_bytes">байты</string>
  <string name="setting_termux_unit_minutes">минуты</string>
  <string name="setting_termux_unit_seconds">секунды</string>
  <string name="setting_termux_unit_steps">шаги</string>
  <string name="setting_termux_verify_allow_external_apps">Истекло время ожидания — возможно, в ~/.termux/termux.properties не задано allow-external-apps=true.</string>
  <string name="setting_termux_verify_no_permission">Разрешение RUN_COMMAND не выдано.</string>
  <string name="setting_termux_verify_not_installed">Termux не установлен.</string>
  <string name="setting_termux_verify_ok">Termux проверен, всё работает.</string>
  <string name="setting_termux_verify_other_error">Проверка не удалась: %s</string>
  <string name="setting_termux_verify_timeout">Тайм-аут проверки</string>
  <string name="setting_termux_verify_timeout_desc">Тайм-аут проверки allow-external-apps через echo. От 3 до 30 секунд.</string>
  <string name="setting_termux_verify_unexpected_output">Неожиданный вывод при проверке.</string>
  <string name="setting_termux_working_dir">Рабочая директория по умолчанию</string>
  <string name="tool_name_app_launcher">Запуск приложений</string>
  <string name="tool_name_archive">Архив (zip)</string>
  <string name="tool_name_browser">Браузер</string>
  <string name="tool_name_cron">Задачи Cron</string>
  <string name="tool_name_ext_storage">Внешнее хранилище</string>
  <string name="tool_name_files">Файлы</string>
  <string name="tool_name_keyboard">Клавиатура агента</string>
  <string name="tool_name_keystore">Keystore</string>
  <string name="tool_name_location">Местоположение</string>
  <string name="tool_name_nfc">NFC</string>
  <string name="tool_name_notif_listener">Прослушивание уведомлений</string>
  <string name="tool_name_notification">Уведомление</string>
  <string name="tool_name_screen_automation">Управление экраном</string>
  <string name="tool_name_shizuku">Shizuku</string>
  <string name="tool_name_sms_send">Отправка SMS</string>
  <string name="tool_name_ssh">SSH</string>
  <string name="tool_name_stt">Распознавание речи</string>
  <string name="tool_name_termux">Termux</string>
  <string name="tool_name_tg_bot">Telegram-бот</string>
  <string name="tool_name_wallpaper">Обои</string>
  <string name="tool_name_wifi">Сведения о WiFi</string>
  <string name="tool_name_workflows">Рабочие процессы</string>

  <!-- Рикка, помощник первого запуска (онбординг) -->
  <string name="onboarding_appearance_glass_bars">Стекло — только панели</string>
  <string name="onboarding_appearance_glass_bars_desc">Верхняя панель и поле ввода. Самый дешёвый вариант</string>
  <string name="onboarding_appearance_glass_note">Стекло требует Android 13+. На этом устройстве выбор сохранится, но рисоваться будет плоско.</string>
  <string name="onboarding_appearance_glass_surfaces">Стекло — везде</string>
  <string name="onboarding_appearance_glass_surfaces_desc">Панели, карточки и кнопки. Тяжелее всего для GPU</string>
  <string name="onboarding_appearance_material">Material 3</string>
  <string name="onboarding_appearance_material_desc">Плоские поверхности, без размытия фона</string>
  <string name="onboarding_appearance_preview">Предпросмотр</string>
  <string name="onboarding_appearance_preview_reply">Вот так. Скруглённо, спокойно, читаемо.</string>
  <string name="onboarding_appearance_preview_user">Как ощущается новый вид?</string>
  <string name="onboarding_appearance_selected">Выбрано</string>
  <string name="onboarding_appearance_subtitle">Material 3 или жидкое стекло — сразу с предпросмотром</string>
  <string name="onboarding_appearance_title">Оформление</string>
  <string name="onboarding_back">Назад</string>
  <string name="onboarding_bubble_appearance">Вот как может выглядеть интерфейс. Стекло тяжелее — берите, только если телефон тянет.</string>
  <string name="onboarding_bubble_check">Быстрая проверка. У красного пункта есть кнопка исправления.</string>
  <string name="onboarding_bubble_done">Всё готово. Меня можно открыть снова из настроек в любой момент.</string>
  <string name="onboarding_bubble_language">Выберите язык, на котором читаете. Приложение переключится сразу.</string>
  <string name="onboarding_bubble_providers">Провайдер — это то, что на самом деле говорит с моделью. Нажмите на него, я подожду.</string>
  <string name="onboarding_bubble_welcome">Привет! Я Рикка. Пять коротких шагов: язык, оформление, провайдеры, проверка. Любой можно пропустить.</string>
  <string name="onboarding_check_battery">Батарея не оптимизирует</string>
  <string name="onboarding_check_battery_ok">Система не будет душить фоновую работу</string>
  <string name="onboarding_check_battery_todo">Агрессивные прошивки режут сеть фоновым службам</string>
  <string name="onboarding_check_continue">Продолжить</string>
  <string name="onboarding_check_model">Модель выбрана</string>
  <string name="onboarding_check_model_ok">У чата есть модель</string>
  <string name="onboarding_check_model_todo">Модели нет — выберите её в настройках провайдеров</string>
  <string name="onboarding_check_permissions">Разрешение на уведомления</string>
  <string name="onboarding_check_permissions_ok">Приложение может показывать уведомления</string>
  <string name="onboarding_check_permissions_todo">Без него фоновые ответы пройдут молча</string>
  <string name="onboarding_check_provider">Провайдер готов</string>
  <string name="onboarding_check_provider_ok">Хотя бы один провайдер настроен</string>
  <string name="onboarding_check_provider_todo">Ни один провайдер пока не настроен</string>
  <string name="onboarding_check_rerun">Проверить снова</string>
  <string name="onboarding_check_subtitle">Четыре вещи, от которых зависит, уйдёт ли первое сообщение</string>
  <string name="onboarding_check_title">Проверка</string>
  <string name="onboarding_done_model">Модель</string>
  <string name="onboarding_done_not_ready">Начать можно, но провайдер ещё не настроен — ответы будут падать, пока его нет.</string>
  <string name="onboarding_done_ready">Всё нужное настроено.</string>
  <string name="onboarding_done_settings_hint">Вернуться можно в любой момент: Настройки → Рикка, ваш помощник.</string>
  <string name="onboarding_done_subtitle">Всё готово</string>
  <string name="onboarding_done_title">Готово</string>
  <string name="onboarding_entry_subtitle">Язык, оформление и провайдеры за пять шагов</string>
  <string name="onboarding_entry_subtitle_done">Настройка пройдена — можно пройти заново</string>
  <string name="onboarding_entry_title">Рикка, ваш помощник</string>
  <string name="onboarding_finish">Начать общение</string>
  <string name="onboarding_fix">Исправить</string>
  <string name="onboarding_language_subtitle">Меняет весь интерфейс, а не только этот экран</string>
  <string name="onboarding_language_title">Язык приложения</string>
  <string name="onboarding_language_unsupported">Язык приложения требует Android 13+. На этой версии переключите его в системных настройках: Настройки → Система → Язык и ввод.</string>
  <string name="onboarding_next">Далее</string>
  <string name="onboarding_provider_missing">Не настроен</string>
  <string name="onboarding_provider_ready">Настроен</string>
  <string name="onboarding_providers_empty">Провайдеров пока нет</string>
  <string name="onboarding_providers_manage">Открыть настройки провайдеров</string>
  <string name="onboarding_providers_subtitle">Откуда берётся модель</string>
  <string name="onboarding_providers_title">Провайдеры</string>
  <string name="onboarding_skip">Пропустить</string>
  <string name="onboarding_start">Поехали</string>
  <string name="onboarding_welcome_body">Помогу выбрать язык, настроить оформление, подключить провайдера и проверить, что всё работает. Любой шаг можно пропустить.</string>
  <string name="onboarding_welcome_subtitle">Ваш помощник в RikkaHub</string>
  <string name="onboarding_welcome_title">Привет, я Рикка</string>
  <!-- Визуальные языки: сам переключатель и короткие подписи для четырёх кнопок охвата -->
  <string name="setting_appearance_language_section">Визуальный язык</string>
  <string name="setting_appearance_language_title">Язык оформления</string>
  <string name="setting_appearance_language_desc">Выставляет скругления, стекло, стиль списка и форму аватара на рекомендованные для языка. Всё, что вы меняли руками, остаётся как было.</string>
  <string name="setting_appearance_language_material3">Material 3</string>
  <string name="setting_appearance_language_liquid_glass">Liquid Glass</string>
  <string name="setting_appearance_language_minimal">Минимал</string>
  <string name="setting_appearance_glass_unsupported_title">В этом языке стекла нет</string>
  <string name="setting_appearance_glass_unsupported_desc">Стекло — часть языка Liquid Glass. Переключите визуальный язык на Liquid Glass, чтобы настроить преломление, охват и размытие.</string>
  <string name="setting_appearance_glass_scope_off_short">Нет</string>
  <string name="setting_appearance_glass_scope_bars_short">Панели</string>
  <string name="setting_appearance_glass_scope_surfaces_short">Поверхн.</string>
  <string name="setting_appearance_glass_scope_full_short">Всё</string>
  <!-- вибродиагностика -->
  <string name="haptics_diag_vibrator">Вибратор: %1$s</string>
  <string name="haptics_diag_yes">есть</string>
  <string name="haptics_diag_no">нет</string>
  <string name="haptics_diag_level">Уровень: %1$s</string>
  <string name="haptics_diag_engine">Движок: %1$s</string>
  <string name="haptics_probe_off">Уровень «Выключен» — вибратор не вызывался. Переключите на «Лёгкий» или «Полный».</string>
  <string name="haptics_probe_result">%1$s: сработало %2$d из %3$d · %4$s</string>
  <string name="haptics_sent">Отправлено: %1$s · %2$s</string>
  <string name="haptics_fell_back">через haptic feedback: %1$s (прямой вибратор: %2$s)</string>
  <string name="haptics_rejected">система отклонила (%1$s)</string>
  <string name="haptics_unavailable">вибратора на устройстве нет (%1$s)</string>
  <string name="haptics_cue_one_shot">%1$d мс, амплитуда %2$d</string>
  <string name="haptics_cue_waveform">%1$d импульса, %2$d мс, амплитуда %3$d</string>
  <!-- провайдеры: пустое состояние и самовключение -->
  <string name="setting_provider_page_setup">Настроить</string>
  <string name="setting_provider_page_empty_title">Ни один провайдер не включён</string>
  <string name="setting_provider_page_empty_desc">Добавьте провайдера, чтобы начать общение</string>
  <string name="setting_provider_page_enabled_toast">Провайдер включён</string>
  <!-- быстрый онбординг провайдеров и подсказки Рикки -->
  <string name="setting_provider_page_quick_add_desc">Выберите провайдера — адрес и стартовая модель подставятся сами. Останется только вставить ключ.</string>
  <string name="setting_provider_page_add_other">Другое — настроить вручную</string>
  <string name="setting_provider_page_paste_from_clipboard">Вставить из буфера: %1$s</string>
  <string name="setting_provider_page_error_invalid_key">Ключ не принят. Проверьте, что он скопирован целиком и что у аккаунта есть доступ к модели %1$s.</string>
  <string name="setting_provider_page_error_invalid_key_noname">Ключ не принят. Проверьте, что он скопирован целиком и что у аккаунта есть доступ к модели.</string>
  <string name="setting_provider_page_error_quota">Ключ рабочий, но на аккаунте кончилась квота (429). Пополните баланс или дождитесь сброса лимита.</string>
  <string name="setting_provider_page_error_model_missing">Модель %1$s недоступна на этом аккаунте. Выберите другую в разделе «Модели».</string>
  <string name="setting_provider_page_error_network">Не удалось достучаться до сервера. Проверьте соединение и адрес (Base URL).</string>
  <string name="setting_provider_page_rikka_no_model">Провайдер есть, модель не выбрана. Показать модели?</string>
  <string name="setting_provider_page_rikka_show_models">Показать модели</string>
  <string name="setting_provider_page_wizard_next">Готово, дальше</string>
  <string name="setting_provider_page_wizard_next_desc">Мастер настройки ждёт — продолжайте к проверке.</string>
  <string name="onboarding_bubble_providers_none">Я пока не могу ответить — нужен провайдер. Начнём с OpenAI?</string>
  <string name="onboarding_providers_start_openai">Начать с OpenAI</string>
  <string name="haptics_test_duration">%1$d мс</string>
  <string name="model_list_default_badge">По умолчанию</string>
  <!-- добавление модели -->
  <string name="setting_provider_page_model_added_and_selected">Модель добавлена и выбрана</string>
  <string name="setting_provider_page_model_id_duplicate">Такая модель уже добавлена</string>
  <string name="setting_appearance_glass_wip_warning">В разработке: возможны обрезки элементов. Если что-то поехало — переключитесь на Material 3.</string>
=======
  <string name="setting_display_page_chain_of_thought_style_title">Стиль размышлений &amp; шагов инструментов</string>
  <string name="setting_display_page_chain_of_thought_style_card">Карточка</string>
  <string name="setting_display_page_chain_of_thought_style_text">Текст</string>
  <string name="chain_of_thought_summary_tools">Использовано инструментов: %1$d</string>
  <string name="chain_of_thought_summary_steps">Шаги: %1$d</string>
  <string name="setting_display_page_swipe_to_conversation_map_title">Смахните влево для карты диалога</string>
  <string name="setting_display_page_swipe_to_conversation_map_desc">Смахните влево на странице чата, чтобы открыть карту диалога. Выключите, чтобы избежать случайного открытия при прокрутке формул или кода.</string>
  <string name="home_page_tab_conversations">Чаты</string>
  <string name="home_page_tab_assistants">Ассистенты</string>
  <string name="home_page_replying">Отвечает…</string>
  <string name="home_page_empty_hint">Нажмите кнопку в правом нижнем углу, чтобы начать первый чат.</string>
  <string name="home_page_detail_placeholder">Выберите чат, чтобы начать</string>
  <string name="home_page_choose_assistant">Выберите ассистента</string>
  <string name="profile_page_tools">Инструменты</string>
  <string name="setting_page_im_mode">Режим IM</string>
  <string name="setting_page_im_mode_desc">Показывать все чаты на главном экране, не разделяя их по ассистентам</string>
  <string name="chat_page_select_messages_to_export">Выберите сообщения для экспорта</string>
  <string name="chat_page_open_conversation_list">Список чатов</string>
  <string name="chat_page_new_conversation">Новый диалог</string>
  <string name="clear">Очистить</string>
  <string name="download">Скачать</string>
  <string name="refresh">Обновить</string>
  <string name="chat_message_previous_branch">Предыдущая ветка</string>
  <string name="chat_message_next_branch">Следующая ветка</string>
  <string name="compress_context_decrease">Уменьшить</string>
  <string name="compress_context_increase">Увеличить</string>
  <string name="conversation_list_pinned">Закреплённые</string>
  <string name="conversation_list_generating">Генерация</string>
  <string name="webview_page_forward">Вперёд</string>
  <string name="media_creation_page_add_reference_image">Добавить референсное изображение</string>
  <string name="setting_provider_page_remove_provider_override">Удалить переопределение провайдера</string>
  <string name="error_card_copy_message">Копировать сообщение об ошибке</string>
  <string name="setting_page_preferences_network_force_http1">Принудительно использовать HTTP/1.1</string>
  <string name="setting_page_preferences_network_force_http1_desc">Попробуйте включить эту опцию, если длинные диалоги завершаются ошибкой \"stream was reset\" при использовании некоторых прокси. Вступает в силу после перезапуска приложения.</string>
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/res/values/strings.xml (1 hunks, 234 lines)

#### HUNK 1 (line 3187)
```
<<<<<<< HEAD

  <!-- Provider, model and assistant resolution failures shown in the chat error card -->
  <string name="error_no_chat_model_selected">No chat model selected. Pick one in Settings → Default models, or send /model in Telegram.</string>
  <string name="error_model_provider_missing">Selected model "%1$s" has no matching provider. Pick a different model in Settings or with /model.</string>
  <string name="error_provider_disabled">Provider "%1$s" is disabled — refusing to send. Re-enable it in Settings → Providers, or pick a different model with /model.</string>
  <string name="error_compression_model_unavailable">No enabled provider is available for compression. Set a different model under "Compress Model" in Settings.</string>
  <string name="error_provider_not_found">Provider not found</string>
  <string name="error_provider_disabled_compression">Provider "%1$s" is disabled — cannot compress. Re-enable it in Settings → Providers, or set a different compression model.</string>
  <string name="error_compressed_summary_failed">Failed to generate the compressed summary</string>
  <string name="error_image_model_not_selected">No image model selected. Pick one in Settings → Models.</string>
  <string name="error_unknown">Unknown error</string>

  <!-- Clipboard, links, updates, files -->
  <string name="error_clipboard_write_failed">Couldn\'t write to the clipboard</string>
  <string name="error_open_url_failed">Couldn\'t open the link: %1$s</string>
  <string name="error_update_failed">Couldn\'t install the update</string>
  <string name="error_export_failed">Export failed: %1$s</string>
  <string name="error_import_failed">Import failed: %1$s</string>
  <string name="error_crop_failed">Couldn\'t crop the image: %1$s</string>
  <string name="error_invalid_font_file">Invalid font file</string>
  <string name="error_backup_restore_failed">Backup restore failed. Your existing data is untouched — import the backup again.</string>
  <string name="error_cherry_studio_no_providers">No importable providers found in this Cherry Studio backup</string>
  <string name="provider_account_imported">Service account imported</string>
  <string name="provider_account_import_failed">Couldn\'t import: %1$s</string>

  <!-- Workspace file and terminal errors -->
  <string name="workspace_error_create_document">Couldn\'t create the destination file</string>
  <string name="workspace_error_open_document">Couldn\'t open the destination file</string>
  <string name="workspace_error_export_failed">Export failed</string>
  <string name="workspace_error_export_file_failed">Couldn\'t export the file</string>
  <string name="workspace_error_export_folder_failed">Couldn\'t export the folder</string>
  <string name="workspace_error_export_item">%1$s: %2$s</string>
  <string name="workspace_error_export_summary">Exported %1$d of %2$d files</string>
  <string name="workspace_error_export_failed_detail">Export failed: %1$s</string>
  <string name="workspace_error_load_files">Couldn\'t load workspace files</string>
  <string name="workspace_error_delete_failed">Delete failed</string>
  <string name="workspace_error_import_file_failed">Import failed</string>
  <string name="workspace_error_rootfs_install_failed">Rootfs installation failed</string>
  <string name="workspace_error_command_failed">Command failed</string>
  <string name="workspace_error_read_file_failed">Couldn\'t read the file</string>
  <string name="workspace_error_save_failed">Couldn\'t save</string>
  <string name="workspace_file_editor_saved">Saved</string>
  <string name="workspace_file_editor_source">Source</string>
  <string name="workspace_file_editor_preview">Preview</string>
  <string name="workspace_detail_export_result_title">Export results</string>
  <string name="workspace_detail_cancel_selection">Cancel selection</string>
  <string name="workspace_detail_select_all">Select all</string>
  <string name="workspace_detail_deselect_all">Deselect all</string>
  <string name="workspace_detail_export_selected">Export (%1$d)</string>
  <string name="workspace_detail_exporting_progress">Exporting %1$d/%2$d</string>
  <string name="workspace_detail_select_file">Select file</string>

  <!-- MCP OAuth flow -->
  <string name="mcp_oauth_required">Authorization required</string>
  <string name="mcp_oauth_authorize">Authorize</string>
  <string name="mcp_oauth_pending">Waiting for you to finish in the browser…</string>
  <string name="mcp_oauth_cancel">Cancel authorization</string>

  <string name="common_enable">Enable</string>
  <string name="setting_provider_page_added">Added</string>
  <string name="setting_page_qq_group_copied">Group number copied</string>

  <!-- Notification channels and bodies -->
  <string name="notification_channel_scheduled_jobs">Scheduled jobs</string>
  <string name="notification_channel_telegram_bot">Telegram bot</string>
  <string name="notification_channel_telegram_errors">Telegram bot errors</string>
  <string name="notification_channel_media_playback">Media playback</string>
  <string name="notification_channel_media_playback_desc">Shows media playback controls</string>
  <string name="notification_channel_autonomous_run">Autonomous run recovery</string>
  <string name="notification_scheduled_job_failed_title">Scheduled job failed</string>
  <string name="notification_scheduled_job_failed_text">%1$s: %2$s</string>
  <string name="notification_telegram_listening_title">Telegram bot listening</string>
  <string name="notification_telegram_routing_body">Routing inbound messages to RikkaHub</string>
  <string name="notification_telegram_rejected_sender">Rejected sender %1$s (chat %2$s). Add it to the whitelist if that was you.</string>
  <string name="notification_telegram_disabled_title">Telegram bot disabled</string>
  <string name="notification_telegram_token_rejected">Token rejected (HTTP %1$d). Set a new token in Settings → Telegram bot.</string>
  <string name="notification_telegram_token_rejected_long">Telegram returned %1$d: %2$s. The bot has been disabled to stop retrying. Set a new token in Settings → Telegram bot, then re-enable it.</string>
  <string name="notification_autonomous_run_interrupted_one">An autonomous run was interrupted</string>
  <string name="notification_autonomous_run_interrupted_many">%1$d autonomous runs were interrupted</string>
  <string name="notification_autonomous_run_interrupted_text">The app was killed mid-run (%1$s). If this keeps happening, check the battery whitelist and foreground service settings.</string>

  <!-- Rikka, the first-run guide (onboarding) -->
  <string name="onboarding_appearance_glass_bars">Glass — bars only</string>
  <string name="onboarding_appearance_glass_bars_desc">Top bar and input panel get the glass. The cheapest option</string>
  <string name="onboarding_appearance_glass_note">Glass needs Android 13+. On this device the choice is saved but drawn flat.</string>
  <string name="onboarding_appearance_glass_surfaces">Glass — everywhere</string>
  <string name="onboarding_appearance_glass_surfaces_desc">Bars, cards and buttons. Heaviest on the GPU</string>
  <string name="onboarding_appearance_material">Material 3</string>
  <string name="onboarding_appearance_material_desc">Flat surfaces, no backdrop blur</string>
  <string name="onboarding_appearance_preview">Preview</string>
  <string name="onboarding_appearance_preview_reply">Like this. Rounded, calm, readable.</string>
  <string name="onboarding_appearance_preview_user">How does the new look feel?</string>
  <string name="onboarding_appearance_selected">Selected</string>
  <string name="onboarding_appearance_subtitle">Material 3 or liquid glass — with a live preview</string>
  <string name="onboarding_appearance_title">Look and feel</string>
  <string name="onboarding_back">Back</string>
  <string name="onboarding_bubble_appearance">This is how the interface can look. Glass is heavier — pick it only if your phone handles it.</string>
  <string name="onboarding_bubble_check">Quick check. Anything red has a fix button next to it.</string>
  <string name="onboarding_bubble_done">All set. You can open me again from Settings any time.</string>
  <string name="onboarding_bubble_language">Pick the language you read in. The whole app switches right away.</string>
  <string name="onboarding_bubble_providers">A provider is what actually talks to the model. Tap one to set it up — I\'ll wait.</string>
  <string name="onboarding_bubble_welcome">Hi! I\'m Rikka. Five short steps: language, look, providers, a quick check. Skip anything you like.</string>
  <string name="onboarding_check_battery">Battery optimisation off</string>
  <string name="onboarding_check_battery_ok">The system won\'t throttle background work</string>
  <string name="onboarding_check_battery_todo">Aggressive ROMs cut the network for background services</string>
  <string name="onboarding_check_continue">Continue</string>
  <string name="onboarding_check_model">Model selected</string>
  <string name="onboarding_check_model_ok">The chat has a model</string>
  <string name="onboarding_check_model_todo">No model — pick one in provider settings</string>
  <string name="onboarding_check_permissions">Notifications allowed</string>
  <string name="onboarding_check_permissions_ok">The app may post notifications</string>
  <string name="onboarding_check_permissions_todo">Without it, background replies stay silent</string>
  <string name="onboarding_check_provider">Provider ready</string>
  <string name="onboarding_check_provider_ok">At least one provider is configured</string>
  <string name="onboarding_check_provider_todo">No provider is configured yet</string>
  <string name="onboarding_check_rerun">Check again</string>
  <string name="onboarding_check_subtitle">Four things that decide whether the first message goes through</string>
  <string name="onboarding_check_title">Check</string>
  <string name="onboarding_done_model">Model</string>
  <string name="onboarding_done_not_ready">You can start, but no provider is set up yet — replies will fail until one is.</string>
  <string name="onboarding_done_ready">Everything needed is configured.</string>
  <string name="onboarding_done_settings_hint">Come back any time: Settings → Rikka, your guide.</string>
  <string name="onboarding_done_subtitle">Everything is ready</string>
  <string name="onboarding_done_title">Done</string>
  <string name="onboarding_entry_subtitle">Language, look and providers in five steps</string>
  <string name="onboarding_entry_subtitle_done">Setup complete — walk through it again</string>
  <string name="onboarding_entry_title">Rikka, your guide</string>
  <string name="onboarding_finish">Start chatting</string>
  <string name="onboarding_fix">Fix</string>
  <string name="onboarding_language_subtitle">Changes the whole interface, not just this screen</string>
  <string name="onboarding_language_title">App language</string>
  <string name="onboarding_language_unsupported">Per-app language needs Android 13+. On this version switch it in system settings: Settings → System → Languages &amp; input.</string>
  <string name="onboarding_next">Next</string>
  <string name="onboarding_provider_missing">Not set up</string>
  <string name="onboarding_provider_ready">Ready</string>
  <string name="onboarding_providers_empty">No providers yet</string>
  <string name="onboarding_providers_manage">Open provider settings</string>
  <string name="onboarding_providers_subtitle">Where the model comes from</string>
  <string name="onboarding_providers_title">Providers</string>
  <string name="onboarding_skip">Skip</string>
  <string name="onboarding_start">Let\'s go</string>
  <string name="onboarding_welcome_body">I\'ll help you choose the language, tune the look, connect a provider and check that everything works. Every step can be skipped.</string>
  <string name="onboarding_welcome_subtitle">Your guide through RikkaHub</string>
  <string name="onboarding_welcome_title">Hello, I\'m Rikka</string>
  <!-- Visual languages: the switch itself and the short labels for the four segment buttons -->
  <string name="setting_appearance_language_section">Visual language</string>
  <string name="setting_appearance_language_title">Design language</string>
  <string name="setting_appearance_language_desc">Sets corners, glass, list style and avatar shape to what the language recommends. Anything you changed by hand stays as it is.</string>
  <string name="setting_appearance_language_material3">Material 3</string>
  <string name="setting_appearance_language_liquid_glass">Liquid Glass</string>
  <string name="setting_appearance_language_minimal">Minimal</string>
  <string name="setting_appearance_glass_unsupported_title">No glass in this language</string>
  <string name="setting_appearance_glass_unsupported_desc">Glass is part of Liquid Glass. Switch the visual language to Liquid Glass to tune refraction, coverage and blur.</string>
  <string name="setting_appearance_glass_scope_off_short">None</string>
  <string name="setting_appearance_glass_scope_bars_short">Bars</string>
  <string name="setting_appearance_glass_scope_surfaces_short">Surfaces</string>
  <string name="setting_appearance_glass_scope_full_short">All</string>
  <!-- вибродиагностика -->
  <string name="haptics_diag_vibrator">Vibrator: %1$s</string>
  <string name="haptics_diag_yes">yes</string>
  <string name="haptics_diag_no">no</string>
  <string name="haptics_diag_level">Level: %1$s</string>
  <string name="haptics_diag_engine">Engine: %1$s</string>
  <string name="haptics_probe_off">Level OFF — the vibrator was never called. Switch to Light or Full.</string>
  <string name="haptics_probe_result">%1$s: fired %2$d of %3$d · %4$s</string>
  <string name="haptics_sent">Sent: %1$s · %2$s</string>
  <string name="haptics_fell_back">via haptic feedback: %1$s (direct vibrator: %2$s)</string>
  <string name="haptics_rejected">rejected by the system (%1$s)</string>
  <string name="haptics_unavailable">no vibrator on this device (%1$s)</string>
  <string name="haptics_cue_one_shot">%1$d ms, amplitude %2$d</string>
  <string name="haptics_cue_waveform">%1$d pulses, %2$d ms, amplitude %3$d</string>
  <!-- провайдеры: пустое состояние и самовключение -->
  <string name="setting_provider_page_setup">Set up</string>
  <string name="setting_provider_page_empty_title">No provider is enabled</string>
  <string name="setting_provider_page_empty_desc">Add a provider to start chatting</string>
  <string name="setting_provider_page_enabled_toast">Provider enabled</string>
  <!-- быстрый онбординг провайдеров и подсказки Рикки -->
  <string name="setting_provider_page_quick_add_desc">Pick a provider — the address and a starting model are filled in. You only need the key.</string>
  <string name="setting_provider_page_add_other">Other — set up manually</string>
  <string name="setting_provider_page_paste_from_clipboard">Paste from clipboard: %1$s</string>
  <string name="setting_provider_page_error_invalid_key">Key rejected. Check that it was copied in full and that the account has access to %1$s.</string>
  <string name="setting_provider_page_error_invalid_key_noname">Key rejected. Check that it was copied in full and that the account has access to the model.</string>
  <string name="setting_provider_page_error_quota">The key works, but the account is out of quota (429). Top up or wait for the limit to reset.</string>
  <string name="setting_provider_page_error_model_missing">%1$s is not available on this account. Pick another model in the Models tab.</string>
  <string name="setting_provider_page_error_network">Couldn\'t reach the server. Check the connection and the Base URL.</string>
  <string name="setting_provider_page_rikka_no_model">The provider is set up, but no model is chosen yet. Show models?</string>
  <string name="setting_provider_page_rikka_show_models">Show models</string>
  <string name="setting_provider_page_wizard_next">Done, next</string>
  <string name="setting_provider_page_wizard_next_desc">The setup wizard is waiting — continue to the check.</string>
  <string name="onboarding_bubble_providers_none">I can\'t answer yet — I need a provider. Start with OpenAI?</string>
  <string name="onboarding_providers_start_openai">Start with OpenAI</string>
  <string name="haptics_test_duration">%1$d ms</string>
  <string name="model_list_default_badge">Default</string>
  <!-- добавление модели -->
  <string name="setting_provider_page_model_added_and_selected">Model added and selected</string>
  <string name="setting_provider_page_model_id_duplicate">This model ID is already added</string>
  <string name="setting_appearance_glass_wip_warning">Work in progress: elements may be clipped. If something breaks, switch to Material 3.</string>
=======
  <string name="setting_display_page_chain_of_thought_style_title">Thinking &amp; tool steps style</string>
  <string name="setting_display_page_chain_of_thought_style_card">Card</string>
  <string name="setting_display_page_chain_of_thought_style_text">Text</string>
  <string name="chain_of_thought_summary_tools">Tools used: %1$d</string>
  <string name="chain_of_thought_summary_steps">Steps: %1$d</string>
  <string name="setting_display_page_swipe_to_conversation_map_title">Swipe Left for Conversation Map</string>
  <string name="setting_display_page_swipe_to_conversation_map_desc">Swipe left on the chat page to open the conversation map. Turn off to avoid opening it by accident while scrolling formulas or code</string>
  <string name="home_page_tab_conversations">Chats</string>
  <string name="home_page_tab_assistants">Assistants</string>
  <string name="home_page_replying">Replying…</string>
  <string name="home_page_empty_hint">Tap the button at the bottom right to start your first chat</string>
  <string name="home_page_detail_placeholder">Select a chat to start</string>
  <string name="home_page_choose_assistant">Choose an assistant</string>
  <string name="profile_page_tools">Tools</string>
  <string name="setting_page_im_mode">IM mode</string>
  <string name="setting_page_im_mode_desc">Show all chats on the home screen instead of separating them by assistant</string>
  <string name="chat_page_select_messages_to_export">Select messages to export</string>
  <string name="chat_page_open_conversation_list">Conversation list</string>
  <string name="chat_page_new_conversation">New conversation</string>
  <string name="clear">Clear</string>
  <string name="download">Download</string>
  <string name="refresh">Refresh</string>
  <string name="chat_message_previous_branch">Previous branch</string>
  <string name="chat_message_next_branch">Next branch</string>
  <string name="compress_context_decrease">Decrease</string>
  <string name="compress_context_increase">Increase</string>
  <string name="conversation_list_pinned">Pinned</string>
  <string name="conversation_list_generating">Generating</string>
  <string name="webview_page_forward">Forward</string>
  <string name="media_creation_page_add_reference_image">Add reference image</string>
  <string name="setting_provider_page_remove_provider_override">Remove provider override</string>
  <string name="error_card_copy_message">Copy error message</string>
  <string name="setting_page_preferences_network_force_http1">Force HTTP/1.1</string>
  <string name="setting_page_preferences_network_force_http1_desc">Try enabling this if long conversations fail with \"stream was reset\" behind some proxies. Takes effect after restarting the app.</string>
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/pages/setting/SettingPreferencesUIPage.kt (3 hunks, 127 lines)

#### HUNK 1 (line 73)
```
<<<<<<< HEAD
import me.rerere.rikkahub.data.datastore.AppearanceSetting
import me.rerere.rikkahub.data.datastore.AvatarShapeOption
import me.rerere.rikkahub.data.datastore.CORNER_SCALE_RANGE
=======
import me.rerere.rikkahub.data.datastore.ChainOfThoughtStyle
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 105)
```
<<<<<<< HEAD
import me.rerere.rikkahub.ui.components.ui.GlassFilledTonalButton
=======
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 3 (line 255)
```
<<<<<<< HEAD
                LazyColumn(
                    modifier = Modifier.fillMaxSize(),
                    contentPadding = contentPadding + PaddingValues(horizontal = 16.dp, vertical = 8.dp),
                    verticalArrangement = Arrangement.spacedBy(16.dp),
                ) {
                    // Помощник: мастер первого запуска можно открыть заново в любой момент
                    item(key = "onboarding") { OnboardingEntry() }
                    // 外观：密度/圆角/对比度/列表/头像/动画/震动/玻璃/字体
                    // 每一项都有默认值且默认等于改动前的样子，所以这一组默认是「不需要动」的状态
                    item {
                        CardGroup(
                            title = { Text(stringResource(R.string.setting_page_appearance_section)) },
                        ) {
                            formItem(
                                headlineContent = { Text(stringResource(R.string.setting_appearance_density_title)) },
                                supportingContent = { Text(stringResource(R.string.setting_appearance_density_desc)) },
                            ) {
                                ConnectedChoiceButtons(
                                    options = UiDensity.entries,
                                    selected = appearance.uiDensity,
                                    onSelect = { density -> updateAppearance { it.copy(uiDensity = density) } },
                                ) { option, selected ->
                                    ConnectedChoiceLabel(text = option.labelUI(), selected = selected)
=======
            }

            item {
                CardGroup {
                    switchItem(
                        checked = displaySetting.showModelIcon,
                        onCheckedChange = { updateDisplaySetting(displaySetting.copy(showModelIcon = it)) },
                        supportingContent = { Text(stringResource(R.string.setting_display_page_chat_list_model_icon_desc)) },
                        headlineContent = { Text(stringResource(R.string.setting_display_page_chat_list_model_icon_title)) },
                    )
                    switchItem(
                        checked = displaySetting.showModelName,
                        onCheckedChange = { updateDisplaySetting(displaySetting.copy(showModelName = it)) },
                        supportingContent = { Text(stringResource(R.string.setting_display_page_show_model_name_desc)) },
                        headlineContent = { Text(stringResource(R.string.setting_display_page_show_model_name_title)) },
                    )
                    switchItem(
                        checked = displaySetting.showDateTimeInMessage,
                        onCheckedChange = { updateDisplaySetting(displaySetting.copy(showDateTimeInMessage = it)) },
                        supportingContent = { Text(stringResource(R.string.setting_display_page_show_datetime_in_message_desc)) },
                        headlineContent = { Text(stringResource(R.string.setting_display_page_show_datetime_in_message_title)) },
                    )
                    switchItem(
                        checked = displaySetting.showTokenUsage,
                        onCheckedChange = { updateDisplaySetting(displaySetting.copy(showTokenUsage = it)) },
                        supportingContent = { Text(stringResource(R.string.setting_display_page_show_token_usage_desc)) },
                        headlineContent = { Text(stringResource(R.string.setting_display_page_show_token_usage_title)) },
                    )
                }
            }

            item {
                CardGroup {
                    switchItem(
                        checked = displaySetting.showThinkingContent,
                        onCheckedChange = { updateDisplaySetting(displaySetting.copy(showThinkingContent = it)) },
                        supportingContent = { Text(stringResource(R.string.setting_display_page_show_thinking_content_desc)) },
                        headlineContent = { Text(stringResource(R.string.setting_display_page_show_thinking_content_title)) },
                    )
                    switchItem(
                        checked = displaySetting.autoCloseThinking,
                        onCheckedChange = { updateDisplaySetting(displaySetting.copy(autoCloseThinking = it)) },
                        supportingContent = { Text(stringResource(R.string.setting_display_page_auto_collapse_thinking_desc)) },
                        headlineContent = { Text(stringResource(R.string.setting_display_page_auto_collapse_thinking_title)) },
                    )
                    formItem(
                        headlineContent = { Text(stringResource(R.string.setting_display_page_chain_of_thought_style_title)) },
                    ) {
                        ConnectedChoiceButtons(
                            options = ChainOfThoughtStyle.entries,
                            selected = displaySetting.chainOfThoughtStyle,
                            onSelect = { updateDisplaySetting(displaySetting.copy(chainOfThoughtStyle = it)) },
                        ) { style, selected ->
                            ConnectedChoiceLabel(
                                text = when (style) {
                                    ChainOfThoughtStyle.CARD -> stringResource(R.string.setting_display_page_chain_of_thought_style_card)
                                    ChainOfThoughtStyle.TEXT -> stringResource(R.string.setting_display_page_chain_of_thought_style_text)
                                },
                                selected = selected,
                            )
                        }
                    }
                    switchItem(
                        checked = displaySetting.enableLatexRendering,
                        onCheckedChange = { updateDisplaySetting(displaySetting.copy(enableLatexRendering = it)) },
                        supportingContent = { Text(stringResource(R.string.setting_display_page_enable_latex_rendering_desc)) },
                        headlineContent = { Text(stringResource(R.string.setting_display_page_enable_latex_rendering_title)) },
                    )
                    switchItem(
                        checked = displaySetting.enableQuoteHighlight,
                        onCheckedChange = { updateDisplaySetting(displaySetting.copy(enableQuoteHighlight = it)) },
                        supportingContent = { Text(stringResource(R.string.setting_display_page_enable_quote_highlight_desc)) },
                        headlineContent = { Text(stringResource(R.string.setting_display_page_enable_quote_highlight_title)) },
                    )
                }
            }

            item {
                CardGroup {
                    formItem(
                        headlineContent = { Text(stringResource(R.string.setting_display_page_chat_font_family_title)) },
                    ) {
                        ConnectedChoiceButtons(
                            options = ChatFontFamily.entries,
                            selected = displaySetting.chatFontFamily,
                            onSelect = { family ->
                                if (family == ChatFontFamily.CUSTOM && displaySetting.chatCustomFontPath.isBlank()) {
                                    fontPickerLauncher.launch(CustomFontMimeTypesUI)
                                } else {
                                    updateDisplaySetting(displaySetting.copy(chatFontFamily = family))
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/service/ChatService.kt (2 hunks, 116 lines)

#### HUNK 1 (line 90)
```
<<<<<<< HEAD
import me.rerere.rikkahub.data.preferences.isWorkspaceToolName
import me.rerere.rikkahub.data.skills.SkillManager
import me.rerere.rikkahub.data.ai.transformers.Base64ImageToLocalFileTransformer
import me.rerere.rikkahub.data.ai.transformers.DocumentAsPromptTransformer
import me.rerere.rikkahub.data.ai.transformers.OcrTransformer
import me.rerere.rikkahub.data.ai.transformers.PlaceholderTransformer
import me.rerere.rikkahub.data.ai.transformers.PromptInjectionTransformer
import me.rerere.rikkahub.data.ai.transformers.RegexOutputTransformer
import me.rerere.rikkahub.data.ai.transformers.TemplateTransformer
import me.rerere.rikkahub.data.ai.transformers.ThinkTagTransformer
import me.rerere.rikkahub.data.ai.transformers.TimeReminderTransformer
import me.rerere.rikkahub.data.ai.transformers.WorkspaceReminderTransformer
=======
import me.rerere.rikkahub.data.datastore.SettingsStore
import me.rerere.rikkahub.data.datastore.getAssistantById
import me.rerere.rikkahub.data.datastore.getCurrentAssistant
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 793)
```
<<<<<<< HEAD
    suspend fun initializeConversation(conversationId: Uuid) {
        getOrCreateSession(conversationId) // 确保 session 存在
        val conversation = conversationRepo.getConversationById(conversationId)
        if (conversation != null) {
            updateConversation(conversationId, conversation)
            settingsStore.updateAssistant(conversation.assistantId)
        } else {
            // A send can race this asynchronous initialization for a brand-new conversation.
            // Once the session already contains a user message, never replace it with the
            // assistant preset that was computed from the stale empty snapshot.
            if (getConversationFlow(conversationId).value.messageNodes.isNotEmpty()) return
            // 新建对话, 并添加预设消息
            val currentSettings = settingsStore.awaitLoaded()
            val assistant = currentSettings.getCurrentAssistant()
            val newConversation = Conversation.ofId(
                id = conversationId,
                assistantId = assistant.id,
                newConversation = true
            ).updateCurrentMessages(assistant.presetMessages)
            updateConversation(conversationId, newConversation)
=======
    /**
     * 加载会话并把当前助手切成会话所属的助手。
     * 会话还不存在时用 [assistantId] 新建（为空则用当前助手）：显式传入，避免其他会话初始化时并发改了当前助手。
     */
    suspend fun initializeConversation(conversationId: Uuid, assistantId: Uuid? = null) {
        withLoadedSession(conversationId, newConversationAssistantId = assistantId) { session ->
            settingsStore.selectAssistant(session.state.value.assistantId)
        }
    }

    private suspend fun ensureInitialized(session: ConversationSession) {
        session.initialize(
            load = { loadConversation(session.id) },
            create = { newConversation(session.id) },
        )
    }

    /** 持有会话引用并确保已加载后执行 [block]；[createIfMissing] 为 false 时数据库里没有就抛 NotFoundException */
    private suspend fun <T> withLoadedSession(
        conversationId: Uuid,
        createIfMissing: Boolean = true,
        newConversationAssistantId: Uuid? = null,
        block: suspend (ConversationSession) -> T,
    ): T = sessionManager.withSession(conversationId) { session ->
        session.initialize(
            load = { loadConversation(conversationId) },
            create = {
                if (!createIfMissing) throw NotFoundException("Conversation not found")
                newConversation(conversationId, newConversationAssistantId)
            },
        )
        block(session)
    }

    // 带上助手的预设消息；[assistantId] 为空或助手已被删除时用当前助手
    private suspend fun newConversation(conversationId: Uuid, assistantId: Uuid? = null): Conversation {
        val settings = settingsStore.awaitLoaded()
        val assistant = assistantId?.let { settings.getAssistantById(it) } ?: settings.getCurrentAssistant()
        return Conversation.ofId(
            id = conversationId,
            assistantId = assistant.id,
            newConversation = true
        ).updateCurrentMessages(assistant.presetMessages)
    }

    // 引入会话配置之前创建的会话没有固定配置，加载时按助手当前的值补上，之后不再随助手变化。
    private suspend fun loadConversation(conversationId: Uuid): Conversation? {
        val conversation = conversationRepo.getConversationById(conversationId) ?: return null
        // settingsFlow 在启动初期还是占位值，固定配置必须基于真实设置
        val bound = conversation.bindConfig(settingsStore.awaitLoaded())
        if (bound !== conversation) conversationRepo.updateConversationConfig(bound)
        return bound
    }

    /**
     * 加载会话后在最新状态上修改并落库。
     * 删除消息或切换分支也可能解除工具审批阻塞，落库后重新检查队列。
     */
    private suspend fun mutate(conversationId: Uuid, transform: (Conversation) -> Conversation): Conversation =
        withLoadedSession(conversationId) { session ->
            session.update(transform)
            session.flush().also { dispatchInbox(conversationId) }
        }

    // 只删上次落库时引用、这次落库不再引用的文件；只在内存里出现过的文件宁可漏删也不误删
    private fun deleteUnreferencedFiles(previous: Conversation, current: Conversation) {
        val session = sessionManager.get(current.id)
        val queuedFiles = (session?.inbox?.state?.value?.messages.orEmpty() +
            listOfNotNull(session?.submittingMessage))
            .flatMap { it.parts }.localFileUrls().map { it.toUri() }
        val retainedFiles = (current.files + queuedFiles).toSet()
        val deletedFiles = previous.files.filter { it !in retainedFiles }
        if (deletedFiles.isNotEmpty()) {
            filesManager.deleteChatFiles(deletedFiles)
            Log.w(TAG, "deleteUnreferencedFiles: $deletedFiles")
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/components/message/ChatMessageNerdLine.kt (4 hunks, 103 lines)

#### HUNK 1 (line 45)
```
<<<<<<< HEAD
import androidx.annotation.VisibleForTesting
import kotlinx.coroutines.launch
=======
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 60)
```
<<<<<<< HEAD
import me.rerere.rikkahub.ui.components.ui.AnimatedValueText
=======
import me.rerere.rikkahub.ui.components.ui.CardGroup
import me.rerere.rikkahub.ui.components.ui.CardGroupScope
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 3 (line 104)
```
<<<<<<< HEAD
                UsageDetails(stats, contextLength)
            }
        },
        state = tooltipState,
        enableUserInput = false,
        modifier = modifier,
    ) {
        ProvideTextStyle(MaterialTheme.typography.labelSmall.copy(color = color)) {
            CompositionLocalProvider(LocalContentColor provides color) {
                FlowRow(
                    horizontalArrangement = Arrangement.spacedBy(6.dp),
                    itemVerticalAlignment = Alignment.CenterVertically,
                    modifier = Modifier
                        .clip(RoundedCornerShape(8.dp))
                        .clickable { scope.launch { tooltipState.show() } }
                        .padding(horizontal = 4.dp, vertical = 2.dp),
                ) {
                    if (stats.steps > 1) {
                        StatsItem(
                            icon = { StatsIcon(HugeIcons.Repeat, stringResource(R.string.chat_message_usage_step_count)) },
                            content = { Text(text = stringResource(R.string.chat_message_usage_steps, stats.steps)) }
                        )
                    }
                    if (stats.tps != null) {
                        StatsItem(
                            icon = { StatsIcon(HugeIcons.Zap, stringResource(R.string.chat_message_usage_speed)) },
                            content = { AnimatedValueText(text = "${stats.tps.toFixed(1)} tok/s") }
                        )
                    }
=======
                if (stats.steps > 1) {
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 4 (line 220)
```
<<<<<<< HEAD
// Generation cost is often a tiny fraction of a cent, so a fixed decimal count would show
// "$0.0000". Render up to 6 decimals and trim trailing zeros (e.g. "$0.0123", "$0.000045").
// A positive cost smaller than 1e-6 would round to zero at 6dp and read as "$0" (free), which
// is misleading; clamp those to a "<$0.000001" form so a real charge never displays as free.
@VisibleForTesting
internal fun formatCost(cost: Double): String {
    val rounded = java.math.BigDecimal(cost)
        .setScale(6, java.math.RoundingMode.HALF_UP)
    if (cost > 0.0 && rounded.signum() == 0) {
        return "<$0.000001"
    }
    val s = rounded.stripTrailingZeros().toPlainString()
    return "$" + s
}

@Composable
private fun UsageDetails(stats: NerdStats, contextLength: Int?) {
    Column(
        verticalArrangement = Arrangement.spacedBy(2.dp),
        modifier = Modifier.padding(vertical = 4.dp),
    ) {
        val total = stats.total
        ContextUsageBar(
            lastUsage = stats.lastUsage,
            contextLength = contextLength,
            modifier = Modifier.padding(bottom = 8.dp),
        )
        if (stats.steps > 1) {
            UsageDetailRow(stringResource(R.string.chat_message_usage_step_count), stats.steps.toString())
            UsageDetailRow(stringResource(R.string.chat_message_usage_total_input), total.promptTokens.exact())
            if (total.cachedTokens > 0) UsageDetailRow(stringResource(R.string.chat_message_usage_total_cached), total.cachedTokens.exact())
            UsageDetailRow(stringResource(R.string.chat_message_usage_total_output), total.completionTokens.exact())
        }
        // Сколько входа пришлось на попадание в кэш: по одному total этого не видно (issue #23).
        val last = stats.lastUsage
        if (last.cachedTokens > 0 && last.promptTokens > 0) {
            val hit = last.cachedTokens.coerceAtMost(last.promptTokens)
            val rate = hit * 100 / last.promptTokens
            UsageDetailRow(stringResource(R.string.stats_page_cache_hit_rate), "$rate%")
        }
        if (stats.tps != null) UsageDetailRow(stringResource(R.string.chat_message_usage_speed), "${stats.tps.toFixed(1)} tok/s")
        if (stats.durationMillis != null) UsageDetailRow(stringResource(R.string.chat_message_usage_duration), "${(stats.durationMillis / 1000f).toFixed(1)}s")
    }
=======
private fun CardGroupScope.usageItem(@StringRes label: Int, value: String) = item(
    trailingContent = { UsageValue(value) },
    headlineContent = { Text(stringResource(label)) },
)

@Composable
private fun UsageValue(text: String, color: Color = Color.Unspecified) {
    Text(
        text = text,
        color = color,
        // 等宽数字，各行的数值对得齐
        style = MaterialTheme.typography.bodyMedium.copy(fontFeatureSettings = "tnum"),
    )
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/pages/chat/ChatPage.kt (4 hunks, 96 lines)

#### HUNK 1 (line 109)
```
<<<<<<< HEAD
import me.rerere.rikkahub.ui.theme.LocalAppearance
import me.rerere.rikkahub.ui.theme.LocalLiquidGlassBackdrop
=======
import me.rerere.rikkahub.ui.hooks.EditStateContent
import me.rerere.rikkahub.ui.hooks.useEditState
import me.rerere.rikkahub.ui.pages.home.isHomeTwoPane
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 398)
```
<<<<<<< HEAD
        CompositionLocalProvider(
            LocalLiquidGlassBackdrop provides scene.chrome,
            LocalSceneBackdrop provides scene,
            LocalGlassLayerBudget provides glassLayerBudget,
            LocalPageGlassLayerBudget provides pageLayerBudget,
        ) {
            Scaffold(
                topBar = {
                    TopBar(
                        settings = setting,
                        assistant = assistant,
                        chatModel = currentChatModel,
                        conversation = conversation,
                        bigScreen = bigScreen,
                        drawerState = drawerState,
                        hazeState = hazeState,
                        showCapsuleBackground = listScrolledUnderTopBar,
                        onNewChat = {
                            navigateToChatPage(navController)
                        },
                        onShowOverview = {
                            selectionState.selecting = false
                            previewMode = true
                        },
                        onExport = {
                            // 跟消息上的分享一样进入多选，默认全选，用户可以再挑
                            previewMode = false
                            selectionState.start(conversation.messageNodes.map { it.id })
                        },
                        onDelete = {
                            showDeleteConfirm = true
                        },
                    )
                },
                bottomBar = {
                    val messageQueue by vm.messageQueue.collectAsStateWithLifecycle()
                    val voiceState by vm.voiceSession.state.collectAsStateWithLifecycle()
                    val backgroundTasks by vm.backgroundTasks.collectAsStateWithLifecycle()
                    var showBackgroundTasks by remember { mutableStateOf(false) }
                    if (showBackgroundTasks) {
                        BackgroundTasksSheet(
                            tasks = backgroundTasks,
                            onStop = vm::stopBackgroundTask,
                            onDismiss = { showBackgroundTasks = false },
                        )
=======
        AssistantBackground(setting = setting, modifier = Modifier.hazeSource(hazeState))
        Scaffold(
            topBar = {
                TopBar(
                    settings = setting,
                    assistant = assistant,
                    chatModel = currentChatModel,
                    conversation = conversation,
                    bigScreen = bigScreen,
                    drawerState = drawerState,
                    onBack = if (imMode && !bigScreen) navController::popBackStack else null,
                    hazeState = hazeState,
                    showCapsuleBackground = listScrolledUnderTopBar,
                    onNewChat = {
                        navigateToChatPage(navController)
                    },
                    onShowOverview = {
                        selectionState.selecting = false
                        previewMode = true
                    },
                    onExport = {
                        // 跟消息上的分享一样进入多选，默认全选，用户可以再挑
                        previewMode = false
                        selectionState.start(conversation.messageNodes.map { it.id })
                    },
                    onDelete = {
                        showDeleteConfirm = true
                    },
                    onUpdateTitle = {
                        vm.updateTitle(it)
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 3 (line 812)
```
<<<<<<< HEAD
                        Icon(HugeIcons.Menu03, stringResource(R.string.menu))
=======
                        Icon(HugeIcons.Menu03, stringResource(R.string.chat_page_open_conversation_list))
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 4 (line 877)
```
<<<<<<< HEAD
                    Icon(HugeIcons.MessageAdd01, stringResource(R.string.chat_page_new_message))
=======
                    Icon(HugeIcons.MessageAdd01, stringResource(R.string.chat_page_new_conversation))
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/components/ui/ChainOfThought.kt (3 hunks, 92 lines)

#### HUNK 1 (line 57)
```
<<<<<<< HEAD
import me.rerere.rikkahub.ui.modifier.rememberAppearanceHaptics
import me.rerere.rikkahub.ui.theme.scaledCornerShape
import me.rerere.rikkahub.utils.mirrorForRtl

/** 思考链卡片的基准圆角，实际半径由外观设置里的 `cornerScale` 换算 */
private val ChainOfThoughtCorner = 20.dp
=======
import me.rerere.rikkahub.data.datastore.ChainOfThoughtStyle
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 96)
```
<<<<<<< HEAD
    forceExpanded: Boolean = false,
=======
    style: ChainOfThoughtStyle = ChainOfThoughtStyle.CARD,
    collapsedSummary: (@Composable () -> Unit)? = null,
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 3 (line 118)
```
<<<<<<< HEAD
    Card(
        modifier = modifier,
        colors = cardColors,
        shape = scaledCornerShape(ChainOfThoughtCorner),
    ) {
        Column(
            modifier = Modifier
                .padding(horizontal = 12.dp, vertical = 4.dp)
                .animateContentSize(
                    animationSpec = MaterialTheme.motionScheme.defaultSpatialSpec()
                ),
        ) {
            val visibleSteps = if (expanded || !canCollapse) {
                steps
            } else {
                steps.takeLast(collapsedVisibleCount)
            }

            // 显示展开/折叠按钮（统一在顶部）
            if (canCollapse) {
                Row(
                    modifier = Modifier
                        .then(
                            if (shouldFillCollapseControlWidth) {
                                Modifier.fillMaxWidth()
                            } else {
                                Modifier
                            }
                        )
                        .clip(MaterialTheme.shapes.small)
                        .clickable {
                            haptics.toggle()
                            userExpanded = !expanded
                        }
                        .padding(vertical = 4.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    // 左侧：图标区域（24.dp，和步骤图标对齐）
                    Box(
                        modifier = Modifier.width(24.dp),
                        contentAlignment = Alignment.Center,
                    ) {
                        Icon(
                            imageVector = if (expanded) HugeIcons.ArrowUp01 else HugeIcons.ArrowDown01,
                            contentDescription = null,
                            modifier = Modifier.size(16.dp),
                            tint = MaterialTheme.colorScheme.primary,
                        )
                    }
=======
    val summary = collapsedSummary.takeIf { style == ChainOfThoughtStyle.TEXT }

    val body: @Composable () -> Unit = {
        // 显示展开/折叠按钮（统一在顶部）
        if (summary != null) {
            ChainOfThoughtSummaryHeader(
                expanded = expanded,
                // 所有步骤都已经露在外面（如第一步就在等待审批）时，没有可展开的内容
                onClick = if (canCollapse) {
                    { expanded = !expanded }
                } else {
                    null
                },
                summary = summary,
            )
        } else if (canCollapse) {
            ChainOfThoughtCollapseControl(
                expanded = expanded,
                hiddenCount = steps.size - collapsedVisibleCount,
                fillMaxWidth = style == ChainOfThoughtStyle.TEXT || expanded || !collapsedAdaptiveWidth,
                iconColumnWidth = style.iconColumnWidth,
                onClick = { expanded = !expanded },
            )
        }
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/RouteActivity.kt (4 hunks, 87 lines)

#### HUNK 1 (line 345)
```
<<<<<<< HEAD
        // Resolve once per composition (not on every recomposition) so a later mutation of the
        // Intent's extras can't flip which rememberNavBackStack() branch below gets called.
        val deepLinkConversationId = remember { intent?.getStringExtra("conversationId") }
        val initialChatIds = remember {
            resolveInitialChatStack(
                deepLinkConversationId = deepLinkConversationId,
                createNewOnStart = readBooleanPreference("create_new_conversation_on_start", true),
                lastConversationId = readStringPreference("lastConversationId", null),
                newId = { Uuid.random().toString() },
            )
        }

        val backStack = if (initialChatIds.size > 1) {
            rememberNavBackStack(Screen.Chat(initialChatIds[0]), Screen.Chat(initialChatIds[1]))
        } else {
            rememberNavBackStack(Screen.Chat(initialChatIds[0]))
        }
=======
        // IM 模式开关放在 SharedPreferences 里：启动时 Settings 可能还没读完，栈底要同步决定
        val startScreen = if (readBooleanPreference(IM_MODE_PREFERENCE, false)) {
            Screen.Home
        } else {
            Screen.Chat(
                id = if (readBooleanPreference("create_new_conversation_on_start", true)) {
                    Uuid.random().toString()
                } else {
                    readStringPreference(
                        "lastConversationId",
                        Uuid.random().toString()
                    ) ?: Uuid.random().toString()
                }
            )
        }

        val backStack = rememberNavBackStack(startScreen)
        val imMode by remember(backStack) { derivedStateOf { backStack.firstOrNull() == Screen.Home } }
        // IM 模式宽屏时首页和聊天页并排；返回键先关掉右侧的会话，和手机上从聊天页返回首页一致
        val listDetailStrategy = rememberListDetailSceneStrategy<NavKey>(
            backNavigationBehavior = BackNavigationBehavior.PopLatest,
            directive = homePaneDirective(),
        )
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 414)
```
<<<<<<< HEAD
                TTSController()
                // Портал оверлеев обязан стоять ВНУТРИ CompositionLocalProvider:
                // содержимое слота компонуется в области хоста и не наследует
                // провайдеры, объявленные ниже по дереву (LocalToaster и прочие).
                OverlayHost {
=======
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 3 (line 455)
```
<<<<<<< HEAD
                                metadata = NavDisplay.transitionSpec { fadeIn() togetherWith fadeOut() }
                                        + NavDisplay.popTransitionSpec { fadeIn() togetherWith fadeOut() }
=======
                                // 经典模式下聊天页是栈底，切换会话用淡入淡出；
                                // IM 模式下它是从 Home 推进来的二级页面，宽屏时作为 Home 右侧的详情栏
                                metadata = if (imMode) {
                                    ListDetailSceneStrategy.detailPane()
                                } else {
                                    NavDisplay.transitionSpec { fadeIn() togetherWith fadeOut() } +
                                        NavDisplay.popTransitionSpec { fadeIn() togetherWith fadeOut() }
                                }
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 4 (line 802)
```
<<<<<<< HEAD
                    // Мастер «Помощник Рикка»: слоем поверх дерева, чтобы не трогать NavDisplay.
                    // Пропуск/финиш пишут флаг в OnboardingStore, и слой гаснет сам.
                    AnimatedVisibility(
                        visible = onboarding?.shouldAutoShow == true && !onboardingHidden,
                        modifier = Modifier.fillMaxSize(),
                        enter = fadeIn(animationSpec = MaterialTheme.motionScheme.defaultEffectsSpec()),
                        exit = fadeOut(animationSpec = MaterialTheme.motionScheme.defaultEffectsSpec()),
                    ) {
                        OnboardingScreen(
                            onOpenProviders = {
                                // Уходим в чужие настройки провайдеров; на возврате LaunchedEffect
                                // выше снимет флаг скрытия, и мастер продолжится с того же шага
                                onboardingHidden = true
                                if (backStack.lastOrNull() != Screen.SettingProvider) {
                                    backStack.add(Screen.SettingProvider)
                                }
                            },
                        )
                    }
=======
                    TTSController(modifier = Modifier.matchParentSize())
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/components/ui/TTSController.kt (4 hunks, 50 lines)

#### HUNK 1 (line 46)
```
<<<<<<< HEAD
import androidx.compose.ui.res.stringResource
import me.rerere.rikkahub.R
=======
import me.rerere.ui.overlay.DraggableOverlay
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 81)
```
<<<<<<< HEAD
        val playbackState by ttsState.playbackState.collectAsStateWithLifecycle()
        var expand by remember { mutableStateOf(false) }
        Surface(
            shape = CircleShape,
            color = MaterialTheme.colorScheme.surface,
            tonalElevation = 4.dp,
            modifier = Modifier.padding(8.dp),
            shadowElevation = 4.dp,
        ) {
            Row(
                modifier = Modifier.padding(4.dp),
                horizontalArrangement = Arrangement.spacedBy(4.dp),
                verticalAlignment = Alignment.CenterVertically,
=======
        AnimatedVisibility(visible = isVisible, enter = fadeIn(), exit = fadeOut()) {
            val playbackState by ttsState.playbackState.collectAsState()
            var expand by remember { mutableStateOf(false) }
            Surface(
                shape = CircleShape,
                color = MaterialTheme.colorScheme.surface,
                tonalElevation = 4.dp,
                modifier = Modifier.padding(8.dp),
                shadowElevation = 4.dp,
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 3 (line 112)
```
<<<<<<< HEAD
                    Icon(
                        imageVector = HugeIcons.Cancel01,
                        contentDescription = stringResource(R.string.accessibility_tts_close),
                    )
                }
=======
                    PlayPauseButton(playbackState = playbackState, ttsState = ttsState)
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 4 (line 155)
```
<<<<<<< HEAD
                ) {
                    Icon(
                        imageVector = if (expand) HugeIcons.ArrowLeft01 else HugeIcons.ArrowRight01,
                        contentDescription = stringResource(if (expand) R.string.accessibility_tts_collapse else R.string.accessibility_tts_expand),
                        // 指向面板的箭头有方向含义，RTL 下镜像
                        modifier = Modifier.mirrorForRtl(),
                    )
=======
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: ai/src/main/java/me/rerere/ai/provider/providers/openai/ResponseAPI.kt (2 hunks, 49 lines)

#### HUNK 1 (line 307)
```
<<<<<<< HEAD
                Log.d(TAG, "onEvent: $id/$type $data")
                if (data.trim() == "[DONE]") {
                    try {
                        sendChunks(decoder.accept(SseEvent(id = id, event = type, data = data)).chunks)
                    } catch (e: Throwable) {
                        Log.w(TAG, "onEvent: failed to finish decoder for [DONE]", e)
                    }
                    completionReceived.set(true)
                    close()
                    return
                }
                // A business error is already a complete response from the provider (context
                // length, moderation refusal, etc.) - classify it before handing the raw event
                // to the decoder so it surfaces as a non-retryable ResponseStreamErrorException
                // instead of a generic decode failure.
                val json = runCatching {
                    json.parseToJsonElement(data).jsonObject
                }.getOrElse { error ->
                    close(
                        ResponseStreamFailureException(
                            receivedMeaningfulOutput = receivedMeaningfulOutput.get(),
                            message = "Response stream contained invalid JSON: ${error.message.orEmpty()}",
                            cause = error,
                        )
                    )
                    return
                }
                val eventType = json["type"]?.jsonPrimitive?.contentOrNull ?: type
                if (eventType == "error" || eventType == "response.failed") {
                    close(parseResponseStreamError(json, eventType))
                    return
                }
=======
                logResponseContent(TAG) { "onEvent: $id/$type $data" }
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 377)
```
<<<<<<< HEAD
                        Log.d(TAG, "onFailure: error body $bodyElement")
                        val detail = bodyElement.parseErrorDetail()
                        val code = (bodyElement as? JsonObject)?.responseErrorText("code")
                        exception = if (code != null && !detail.message.orEmpty().contains(code, ignoreCase = true)) {
                            IOException("$code: ${detail.message.orEmpty()}", detail)
                        } else {
                            detail
                        }
=======
                        logResponseContent(TAG) { "onFailure: $bodyElement" }
                        exception = bodyElement.parseErrorDetail()
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/utils/TimeUtil.kt (1 hunks, 43 lines)

#### HUNK 1 (line 71)
```
<<<<<<< HEAD

private fun isMonthFirstLocale(locale: Locale): Boolean {
    val monthFirstCountries = setOf(
        "US", // 美国
        "PH", // 菲律宾
        "CA", // 加拿大(虽然魁北克可能使用日-月格式)
        "CN", // 中国
        "TW", // 台湾 (9月20日)
        "HK", // 香港
        "MO", // 澳门
    )
    return monthFirstCountries.contains(locale.country)
}

/**
 * Phase 12 — relative-time formatter, used by the Workflows list / detail "Ran 2h ago"
 * subtitle. Uses string-resource ids so the caller can pass the localised forms in.
 *
 * Bands: <60s "just now", <60m "Xm ago", <24h "Xh ago", else "Xd ago".
 *
 * The caller passes the string-resource id args from the calling Composable (rather than
 * pulling them in here) so this stays free of Compose deps.
 */
data class RelativeTimeStrings(
    val justNow: String,
    val secondsAgo: String,
    val minutesAgo: String,
    val hoursAgo: String,
    val daysAgo: String,
)

fun formatRelativeAgo(thenMs: Long, nowMs: Long, strings: RelativeTimeStrings): String {
    val deltaSec = ((nowMs - thenMs) / 1000L).coerceAtLeast(0)
    return when {
        deltaSec < 60 -> if (deltaSec < 5) strings.justNow else String.format(strings.secondsAgo, deltaSec)
        deltaSec < 60 * 60 -> String.format(strings.minutesAgo, deltaSec / 60)
        deltaSec < 24 * 60 * 60 -> String.format(strings.hoursAgo, deltaSec / 3600)
        else -> String.format(strings.daysAgo, deltaSec / 86400)
    }
}
=======
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/pages/chat/ChatDrawerVM.kt (1 hunks, 39 lines)

#### HUNK 1 (line 153)
```
<<<<<<< HEAD

    fun requestRenameConversation(conversation: Conversation) {
        _conversationToRename.value = conversation
    }

    fun dismissRenameConversation() {
        _conversationToRename.value = null
    }

    fun renameConversation(conversationId: Uuid, title: String) {
        val trimmed = title.trim()
        _conversationToRename.value = null
        if (trimmed.isEmpty()) return
        viewModelScope.launch {
            // 经 ChatService 重命名：活跃会话会先同步内存态，避免后续整对象保存覆盖标题
            chatService.renameConversation(conversationId, trimmed)
        }
    }

    private fun Conversation.sortDate(sortOrder: ConversationSortOrder): LocalDate {
        val instant = when (sortOrder) {
            ConversationSortOrder.UPDATE_TIME -> updateAt
            ConversationSortOrder.CREATE_TIME -> createAt
        }
        return instant.atZone(ZoneId.systemDefault()).toLocalDate()
    }

    private fun getDateLabel(date: LocalDate): String {
        val today = LocalDate.now()
        val yesterday = today.minusDays(1)
        return when (date) {
            today -> context.getString(R.string.chat_page_today)
            yesterday -> context.getString(R.string.chat_page_yesterday)
            else -> date.toLocalString(date.year != today.year)
        }
    }
=======
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/data/datastore/DefaultProviders.kt (1 hunks, 37 lines)

#### HUNK 1 (line 185)
```
<<<<<<< HEAD
        id = Uuid.parse("1b1395ed-b702-4aeb-8bc1-b681c4456953"),
        name = "AiHubMix",
        baseUrl = "https://aihubmix.com/v1",
        apiKey = "",
        enabled = false,
        builtIn = true,
        description = {
            Text(
                text = buildAnnotatedString {
                    append("提供 OpenAI、Claude、Google Gemini 等主流模型的高并发和稳定服务")
                    appendLine()
                    append("官网：")
                    withLink(LinkAnnotation.Url("https://aihubmix.com?aff=pG7r")) {
                        withStyle(SpanStyle(MaterialTheme.colorScheme.primary)) {
                            append("https://aihubmix.com")
                        }
                    }
                    appendLine()
                    append("充值: ")
                    withLink(LinkAnnotation.Url("https://console.aihubmix.com/topup")) {
                        withStyle(SpanStyle(MaterialTheme.colorScheme.primary)) {
                            append("https://console.aihubmix.com/topup")
                        }
                    }
                }
            )
        },
        shortDescription = {
            Text(
                text = "支持gpt, claude, gemini等200+模型"
            )
        },
    ),
    ProviderSetting.OpenAI(
=======
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/components/ai/CompressContextDialog.kt (1 hunks, 36 lines)

#### HUNK 1 (line 94)
```
<<<<<<< HEAD
                        Spacer(modifier = Modifier.width(12.dp))
                        Text(stringResource(R.string.chat_page_compressing))
=======
                        FilledTonalIconButton(
                            onClick = { keepRecentText = (keepRecentMessages - 1).toString() },
                            enabled = keepRecentMessages > 0,
                        ) {
                            Icon(HugeIcons.Remove01, contentDescription = stringResource(R.string.compress_context_decrease))
                        }
                        BasicTextField(
                            value = keepRecentText,
                            onValueChange = { input ->
                                val digits = input.filter { it.isDigit() }.take(4)
                                keepRecentText = digits.trimStart('0').ifEmpty { digits.take(1) }
                            },
                            singleLine = true,
                            keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                            textStyle = MaterialTheme.typography.titleMediumEmphasized.copy(
                                color = MaterialTheme.colorScheme.onSurface,
                                textAlign = TextAlign.Center,
                            ),
                            cursorBrush = SolidColor(MaterialTheme.colorScheme.primary),
                            modifier = Modifier
                                .padding(horizontal = 4.dp)
                                .width(56.dp)
                                .background(
                                    color = MaterialTheme.colorScheme.surfaceContainerHighest,
                                    shape = RoundedCornerShape(12.dp),
                                )
                                .padding(vertical = 8.dp),
                        )
                        FilledTonalIconButton(onClick = { keepRecentText = (keepRecentMessages + 1).toString() }) {
                            Icon(HugeIcons.Add01, contentDescription = stringResource(R.string.compress_context_increase))
                        }
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/pages/setting/SettingProviderPage.kt (2 hunks, 34 lines)

#### HUNK 1 (line 226)
```
<<<<<<< HEAD
                            Icon(HugeIcons.Cancel01, contentDescription = stringResource(R.string.accessibility_clear_text))
=======
                            Icon(HugeIcons.Cancel01, contentDescription = stringResource(R.string.clear))
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 777)
```
<<<<<<< HEAD
// Шит с готовыми провайдерами и диалог конфигурации держим отдельно от кнопки в тулбаре: тот же
// поток открывается из пустого состояния на странице, иначе пришлось бы держать две копии.
@Composable
private fun AddProviderFlow(
    visible: Boolean,
    presets: List<QuickAddProvider>,
    startWith: ProviderSetting?,
    onStartWithHandled: () -> Unit,
    onDismissRequest: () -> Unit,
    onAdd: (ProviderSetting) -> Unit,
) {
    val dialogState = useEditState<ProviderSetting> {
        onAdd(it.trimmedForSave())
    }
    // Курсор сразу в поле ключа: после выбора готового провайдера это единственное, что осталось
    var focusKey by remember { mutableStateOf(false) }
    val keyFocusRequester = remember { FocusRequester() }

    fun openConfig(provider: ProviderSetting) {
        // У аккаунтных провайдеров поля ключа нет — там кнопка входа
        focusKey = provider is ProviderSetting.ApiKey
        dialogState.open(provider)
=======
    IconButton(
        onClick = { showSheet = true }
    ) {
        Icon(HugeIcons.Add01, stringResource(R.string.add))
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/components/richtext/HighlightCodeBlock.kt (1 hunks, 33 lines)

#### HUNK 1 (line 505)
```
<<<<<<< HEAD

class HighlightCodeVisualTransformation(
    val language: String,
    val highlighter: CodeHighlighter,
    val darkMode: Boolean
) : VisualTransformation {
    override fun filter(text: AnnotatedString): TransformedText {
        val annotatedString = try {
            val colorPalette = if (darkMode) AtomOneDarkPalette else AtomOneLightPalette
            if (text.text.isEmpty()) {
                AnnotatedString("")
            } else {
                val tokens = highlighter.highlight(text.text, language)
                buildAnnotatedString {
                    tokens.forEach { token ->
                        buildHighlightText(token, colorPalette)
                    }
                }
            }
        } catch (e: Exception) {
            Log.e(TAG, "HighlightCodeVisualTransformation: failed to highlight code", e)
            AnnotatedString(text.text)
        }

        return TransformedText(
            text = annotatedString,
            offsetMapping = OffsetMapping.Identity
        )
    }
}
=======
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: ai/src/main/java/me/rerere/ai/provider/providers/google/GoogleProvider.kt (4 hunks, 26 lines)

#### HUNK 1 (line 76)
```
<<<<<<< HEAD
import me.rerere.common.android.Logging
=======
import me.rerere.ai.util.logResponseContent
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 183)
```
<<<<<<< HEAD
                val body = response.body.string()
                Log.d(TAG, "listModels: $body")
=======
                val body = response.body?.string() ?: error("empty body")
                logResponseContent(TAG) { "listModels: $body" }
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 3 (line 341)
```
<<<<<<< HEAD
                } catch (e: IllegalStateException) {
                    // Deliberate stream termination raised by the decoder itself
                    // (e.g. a prompt-feedback block reason), not a parse failure.
                    Log.e(TAG, "Stream terminated: $data", e)
=======
                } catch (e: Throwable) {
                    Log.e(TAG, "Failed to parse stream event", e)
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 4 (line 373)
```
<<<<<<< HEAD
                            Log.d(TAG, "onFailure: error body $bodyElement")
=======
                            logResponseContent(TAG) { "onFailure: $bodyElement" }
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/components/message/ChatMessageTools.kt (2 hunks, 26 lines)

#### HUNK 1 (line 72)
```
<<<<<<< HEAD
import me.rerere.ui.components.DotLoading
import me.rerere.rikkahub.ui.context.LocalToaster
=======
import me.rerere.ai.ui.ServerToolStatus
import kotlinx.serialization.json.JsonNull
import me.rerere.common.http.jsonObjectOrNull
import me.rerere.hugeicons.stroke.AlertCircle
import me.rerere.rikkahub.data.datastore.ChainOfThoughtStyle
import me.rerere.rikkahub.ui.components.ui.StepContentBlock
import me.rerere.rikkahub.ui.components.ui.stepIconTint
import me.rerere.rikkahub.ui.components.ui.stepLabelColor
import me.rerere.rikkahub.ui.components.ui.stepLabelMaxLines
import me.rerere.rikkahub.ui.components.ui.stepLabelTextStyle
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 232)
```
<<<<<<< HEAD
    // Summary detection is delegated to the registered renderer; image output, webview
    // cards, and denial reasons are common to all tools.
    val hasExtraContent = renderer.hasSummary(context) || isDenied || images.isNotEmpty() || webviewParts.isNotEmpty()
=======
    // 摘要由注册的渲染器决定; 图片输出与拒绝原因为所有工具通用
    val hasExtraContent = renderer.hasSummary(context) || isDenied || images.isNotEmpty()
    // 行点击固定用来打开详情，没有地方切换展开，文本样式下普通摘要就一直收起；
    // 但等待审批（要看清批准的是什么）、被拒绝（拒绝原因）、有图片输出时必须直接显示
    val alwaysShowContent = isPending || isDenied || images.isNotEmpty()
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/data/repository/ConversationRepository.kt (2 hunks, 23 lines)

#### HUNK 1 (line 511)
```
<<<<<<< HEAD
            chatModelId = encodeChatModelId(conversation.chatModelId),
            config = conversation.config?.let { JsonInstant.encodeToString(it) } ?: "",
=======
            config = conversation.config?.let { JsonInstant.encodeToString(it).replaceLoneSurrogates() } ?: "",
            preview = conversation.computePreview().replaceLoneSurrogates(),
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 702)
```
<<<<<<< HEAD
                page.forEach { entity -> nodes.add(toMessageNode(entity)) }
=======
                page.forEach { entity ->
                    val messages = decodeNodeMessages(entity) ?: return@forEach
                    val nodeId = Uuid.parse(entity.id)
                    nodes.add(
                        MessageNode(
                            id = nodeId,
                            messages = messages,
                            selectIndex = entity.selectIndex,
                            isFavorite = favoriteNodeIds.contains(nodeId)
                        )
                    )
                }
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/pages/chat/ChatDrawer.kt (2 hunks, 21 lines)

#### HUNK 1 (line 254)
```
<<<<<<< HEAD
                            contentDescription = stringResource(R.string.accessibility_edit_nickname),
=======
                            contentDescription = stringResource(R.string.edit),
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 404)
```
<<<<<<< HEAD
                        icon = { Icon(HugeIcons.Sparkles, null) },
                        label = { Text(stringResource(R.string.menu)) },
                        contentDescription = stringResource(R.string.menu),
                        onClick = { showMenuPopup = true },
=======
                        icon = {
                            Icon(HugeIcons.Sparkles, null)
                        },
                        label = {
                            Text(stringResource(R.string.menu))
                        },
                        onClick = {
                            showMenuPopup = true
                        },
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/pages/chat/ConversationExport.kt (1 hunks, 20 lines)

#### HUNK 1 (line 655)
```
<<<<<<< HEAD
    // parts is a snapshot list mutated in place, so identity/equals won't change with content:
    // key on size + last element hash to refresh the grouping when new parts arrive.
    val groupedParts = remember(
        message.parts.size,
        message.parts.lastOrNull()?.hashCode(),
        options.includeReasoning,
    ) { parts.groupMessageParts() }
=======
    val groupedParts = remember(parts) { parts.groupMessageParts() }
    // 跟聊天页一样用聊天字体和字号缩放
    val chatFontFamily = LocalChatFontFamily.current ?: rememberChatFontFamily(settings.displaySetting)
    val fontSizeRatio = settings.displaySetting.fontSizeRatio
    val bodyMedium = MaterialTheme.typography.bodyMedium
    val textStyle = bodyMedium.copy(
        fontSize = bodyMedium.fontSize * fontSizeRatio,
        lineHeight = bodyMedium.lineHeight * fontSizeRatio,
        fontFamily = chatFontFamily,
    )
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/pages/assistant/detail/AssistantLocalToolPage.kt (2 hunks, 17 lines)

#### HUNK 1 (line 12)
```
<<<<<<< HEAD
=======
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.consumeWindowInsets
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 352)
```
<<<<<<< HEAD
            .padding(16.dp)
            .verticalScroll(rememberScrollState())
            .imePadding(),
=======
            .padding(innerPadding)
            .consumeWindowInsets(innerPadding)
            .imePadding()
            .verticalScroll(rememberScrollState())
            .padding(horizontal = 16.dp)
            .padding(bottom = 16.dp),
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/pages/chat/ConversationList.kt (3 hunks, 15 lines)

#### HUNK 1 (line 363)
```
<<<<<<< HEAD
                    contentDescription = stringResource(R.string.accessibility_pinned),
=======
                    contentDescription = stringResource(R.string.conversation_list_pinned),
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 373)
```
<<<<<<< HEAD
                val loadingDescription = stringResource(R.string.accessibility_loading)
=======
                val generatingLabel = stringResource(R.string.conversation_list_generating)
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 3 (line 384)
```
<<<<<<< HEAD
                            contentDescription = loadingDescription
=======
                            contentDescription = generatingLabel
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/pages/imggen/ImgGenPage.kt (3 hunks, 15 lines)

#### HUNK 1 (line 157)
```
<<<<<<< HEAD
                            contentDescription = stringResource(R.string.accessibility_new_session)
=======
                            contentDescription = stringResource(R.string.media_creation_page_new_session)
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 444)
```
<<<<<<< HEAD
                    contentDescription = stringResource(R.string.accessibility_add_reference_image)
=======
                    contentDescription = stringResource(R.string.media_creation_page_add_reference_image)
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 3 (line 759)
```
<<<<<<< HEAD
                                                    contentDescription = stringResource(R.string.accessibility_copy_prompt),
=======
                                                    contentDescription = stringResource(R.string.media_creation_page_copy_prompt),
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/pages/webview/WebViewPage.kt (3 hunks, 15 lines)

#### HUNK 1 (line 102)
```
<<<<<<< HEAD
                        Icon(HugeIcons.Refresh01, contentDescription = stringResource(R.string.accessibility_refresh_page))
=======
                        Icon(HugeIcons.Refresh01, contentDescription = stringResource(R.string.refresh))
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 113)
```
<<<<<<< HEAD
                        Icon(HugeIcons.ArrowRight01, contentDescription = stringResource(R.string.accessibility_forward))
=======
                        Icon(HugeIcons.ArrowRight01, contentDescription = stringResource(R.string.webview_page_forward))
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 3 (line 124)
```
<<<<<<< HEAD
                        Icon(HugeIcons.MoreVertical, contentDescription = stringResource(R.string.accessibility_more_options))
=======
                        Icon(HugeIcons.MoreVertical, contentDescription = stringResource(R.string.more_options))
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/di/ViewModelModule.kt (1 hunks, 13 lines)

#### HUNK 1 (line 26)
```
<<<<<<< HEAD
=======
import me.rerere.rikkahub.ui.pages.favorite.FavoriteVM
import me.rerere.rikkahub.ui.pages.history.HistoryVM
import me.rerere.rikkahub.ui.pages.home.HomeVM
import me.rerere.rikkahub.ui.pages.home.ProfileVM
import me.rerere.rikkahub.ui.pages.imggen.ImgGenVM
import me.rerere.rikkahub.ui.pages.mediacreation.MediaCreationSessionsVM
import me.rerere.rikkahub.ui.pages.mediacreation.MediaCreationVM
import me.rerere.rikkahub.ui.pages.memory.MemoryFileVM
import me.rerere.rikkahub.ui.pages.quickstart.QuickStartVM
import me.rerere.rikkahub.ui.pages.search.SearchVM
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: gradle/libs.versions.toml (2 hunks, 13 lines)

#### HUNK 1 (line 36)
```
<<<<<<< HEAD
=======
google-services = "4.6.0"
firebase-bom = "35.2.0"
firebase-crashlytics = "3.0.8"
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 50)
```
<<<<<<< HEAD
floatingx = "3.0.0"
haze = "2.1.0"
backdrop = "2.0.2"
=======
haze = "2.2.0"
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/data/db/AppDatabaseFactory.kt (2 hunks, 10 lines)

#### HUNK 1 (line 17)
```
<<<<<<< HEAD
import me.rerere.rikkahub.data.db.migrations.Migration_33_34
=======
import me.rerere.rikkahub.data.db.migrations.Migration_34_35
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 41)
```
<<<<<<< HEAD
                Migration_33_34,
=======
                Migration_34_35,
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/components/message/ChatMessage.kt (1 hunks, 10 lines)

#### HUNK 1 (line 412)
```
<<<<<<< HEAD
                        forceExpanded = hasPendingApproval,
=======
                        style = chainOfThoughtStyle,
                        collapsedSummary = if (isSingleStep) {
                            null
                        } else {
                            { ThinkingStepsSummary(steps = block.steps, loading = loading) }
                        },
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/components/message/ChatMessageBranch.kt (2 hunks, 10 lines)

#### HUNK 1 (line 45)
```
<<<<<<< HEAD
                contentDescription = stringResource(R.string.accessibility_previous_branch),
=======
                contentDescription = stringResource(R.string.chat_message_previous_branch),
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 81)
```
<<<<<<< HEAD
                contentDescription = stringResource(R.string.accessibility_next_branch),
=======
                contentDescription = stringResource(R.string.chat_message_next_branch),
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/components/richtext/Markdown.kt (2 hunks, 10 lines)

#### HUNK 1 (line 397)
```
<<<<<<< HEAD
                    contentDescription = stringResource(R.string.accessibility_copy_table),
=======
                    contentDescription = stringResource(R.string.copy),
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 416)
```
<<<<<<< HEAD
                    contentDescription = stringResource(R.string.accessibility_download_table),
=======
                    contentDescription = stringResource(R.string.download),
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/pages/setting/SettingProviderDetailPage.kt (2 hunks, 10 lines)

#### HUNK 1 (line 1795)
```
<<<<<<< HEAD
                            Icon(HugeIcons.Tools, contentDescription = stringResource(R.string.accessibility_edit_override))
=======
                            Icon(HugeIcons.Tools, contentDescription = stringResource(R.string.setting_provider_page_configure_provider_override))
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 1806)
```
<<<<<<< HEAD
                            Icon(HugeIcons.Cancel01, contentDescription = stringResource(R.string.accessibility_remove_override))
=======
                            Icon(HugeIcons.Cancel01, contentDescription = stringResource(R.string.setting_provider_page_remove_provider_override))
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: ui/src/main/java/me/rerere/ui/components/Select.kt (2 hunks, 10 lines)

#### HUNK 1 (line 84)
```
<<<<<<< HEAD
                    contentDescription = stringResource(R.string.accessibility_expand_options)
=======
                    contentDescription = null
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

#### HUNK 2 (line 154)
```
<<<<<<< HEAD
                        contentDescription = stringResource(R.string.accessibility_expand_options)
=======
                        contentDescription = stringResource(R.string.select_toggle_options)
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: README.md (1 hunks, 9 lines)

#### HUNK 1 (line 28)
```
<<<<<<< HEAD
> Форк не связан с мейнтейнерами upstream. Баги агентского слоя — сюда; баги самого чат-клиента —
> в [upstream](https://github.com/rikkahub/rikkahub).
=======
> <a href="https://sub2api.sin.fan/?utm_source=github&utm_medium=sponsor&utm_campaign=rikkahub"><img src="docs/sponsors/miyu.png" alt="MIYU's AI" width="20" /></a> <b><a href="https://sub2api.sin.fan/?utm_source=github&utm_medium=sponsor&utm_campaign=rikkahub">MIYU's AI</a></b> · <sub>Sponsor</sub><br />
> <sub>拒绝模型降智，把高端模型价格打穿！<b>自营稳定号池</b>，<b>Codex 低至 0.04 倍率起</b>，<b>满血 Claude 0.65 倍率起</b>，原生直连不阉割思考深度。填入 Key 开箱即用 👉 <a href="https://sub2api.sin.fan/?utm_source=github&utm_medium=sponsor&utm_campaign=rikkahub">立即体验</a></sub>

## 💖 Sponsors
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/components/message/ChatMessageReasoning.kt (1 hunks, 9 lines)

#### HUNK 1 (line 233)
```
<<<<<<< HEAD
                ReasoningTitle(title = thinkingTitle)
=======
                ReasoningTitle(
                    title = thinkingTitle!!,
                    style = stepLabelTextStyle.copy(fontFamily = chatFontFamily),
                    color = stepLabelColor(),
                )
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/build.gradle.kts (1 hunks, 7 lines)

#### HUNK 1 (line 26)
```
<<<<<<< HEAD
        versionCode = (findProperty("agentVersionCode") as String?)?.toInt() ?: 202
        versionName = (findProperty("agentVersionName") as String?) ?: "3.3.4-agent.6"
=======
        versionCode = 202
        versionName = "3.4.0"
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: ai/src/main/java/me/rerere/ai/provider/providers/openai/ChatCompletionsAPI.kt (1 hunks, 5 lines)

#### HUNK 1 (line 223)
```
<<<<<<< HEAD
                        Log.d(TAG, "onFailure: error body $bodyElement")
=======
                        logResponseContent(TAG) { "onFailure: $bodyElement" }
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/components/ai/ModelList.kt (1 hunks, 5 lines)

#### HUNK 1 (line 251)
```
<<<<<<< HEAD
                        contentDescription = stringResource(R.string.accessibility_clear_model_selection)
=======
                        contentDescription = stringResource(R.string.clear)
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/components/ui/Emoji.kt (1 hunks, 5 lines)

#### HUNK 1 (line 102)
```
<<<<<<< HEAD
                                contentDescription = stringResource(R.string.accessibility_search)
=======
                                contentDescription = null
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/components/ui/ErrorCard.kt (1 hunks, 5 lines)

#### HUNK 1 (line 198)
```
<<<<<<< HEAD
                    contentDescription = stringResource(R.string.accessibility_copy_error_message),
=======
                    contentDescription = stringResource(R.string.error_card_copy_message),
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/ui/components/ui/UIAvatar.kt (1 hunks, 5 lines)

#### HUNK 1 (line 189)
```
<<<<<<< HEAD
                    contentDescription = stringResource(R.string.accessibility_edit_avatar),
=======
                    contentDescription = stringResource(R.string.edit),
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: app/src/main/java/me/rerere/rikkahub/utils/UpdateChecker.kt (1 hunks, 5 lines)

#### HUNK 1 (line 25)
```
<<<<<<< HEAD
import me.rerere.rikkahub.R
=======
import me.rerere.rikkahub.data.datastore.Settings
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```

### FILE: ui/src/main/res/values-ru/strings.xml (1 hunks, 5 lines)

#### HUNK 1 (line 33)
```
<<<<<<< HEAD
  <string name="accessibility_expand_options">Развернуть параметры</string>
=======
  <string name="select_toggle_options">Показать параметры</string>
>>>>>>> 8263ac23ba61fd7eb214f37a63fe714b5ef1685e
```
