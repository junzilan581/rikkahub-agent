# Upstream sync report

| item | value |
|---|---|
| Fork | `junzilan581/rikkahub-agent` |
| Target branch | `agent-3.3.4` |
| Upstream | `rikkahub/rikkahub@master` |
| Upstream commit | `8263ac23b` (2026-12-18T21:27:31+08:00) |
| Local HEAD | `bae59d519` (2026-12-19T19:20:52+08:00) |
| Merge base | `4a05c4087` (2026-12-02T18:03:15+08:00) |
| Commits | local ahead **727**, behind **41** |

## Default merge

**Conflicts**

Conflicting files: **43**

Conflict types:
```
     43 UU
```

<details><summary>All conflicting files (43)</summary>

```
README.md
ai/src/main/java/me/rerere/ai/provider/providers/google/GoogleProvider.kt
ai/src/main/java/me/rerere/ai/provider/providers/openai/ChatCompletionsAPI.kt
ai/src/main/java/me/rerere/ai/provider/providers/openai/ResponseAPI.kt
app/build.gradle.kts
app/src/main/java/me/rerere/rikkahub/RouteActivity.kt
app/src/main/java/me/rerere/rikkahub/data/datastore/DefaultProviders.kt
app/src/main/java/me/rerere/rikkahub/data/db/AppDatabaseFactory.kt
app/src/main/java/me/rerere/rikkahub/data/repository/ConversationRepository.kt
app/src/main/java/me/rerere/rikkahub/di/ViewModelModule.kt
app/src/main/java/me/rerere/rikkahub/service/ChatService.kt
app/src/main/java/me/rerere/rikkahub/ui/components/ai/CompressContextDialog.kt
app/src/main/java/me/rerere/rikkahub/ui/components/ai/ModelList.kt
app/src/main/java/me/rerere/rikkahub/ui/components/message/ChatMessage.kt
app/src/main/java/me/rerere/rikkahub/ui/components/message/ChatMessageBranch.kt
app/src/main/java/me/rerere/rikkahub/ui/components/message/ChatMessageNerdLine.kt
app/src/main/java/me/rerere/rikkahub/ui/components/message/ChatMessageReasoning.kt
app/src/main/java/me/rerere/rikkahub/ui/components/message/ChatMessageTools.kt
app/src/main/java/me/rerere/rikkahub/ui/components/richtext/HighlightCodeBlock.kt
app/src/main/java/me/rerere/rikkahub/ui/components/richtext/Markdown.kt
app/src/main/java/me/rerere/rikkahub/ui/components/ui/ChainOfThought.kt
app/src/main/java/me/rerere/rikkahub/ui/components/ui/Emoji.kt
app/src/main/java/me/rerere/rikkahub/ui/components/ui/ErrorCard.kt
app/src/main/java/me/rerere/rikkahub/ui/components/ui/TTSController.kt
app/src/main/java/me/rerere/rikkahub/ui/components/ui/UIAvatar.kt
app/src/main/java/me/rerere/rikkahub/ui/pages/assistant/detail/AssistantLocalToolPage.kt
app/src/main/java/me/rerere/rikkahub/ui/pages/chat/ChatDrawer.kt
app/src/main/java/me/rerere/rikkahub/ui/pages/chat/ChatDrawerVM.kt
app/src/main/java/me/rerere/rikkahub/ui/pages/chat/ChatPage.kt
app/src/main/java/me/rerere/rikkahub/ui/pages/chat/ConversationExport.kt
app/src/main/java/me/rerere/rikkahub/ui/pages/chat/ConversationList.kt
app/src/main/java/me/rerere/rikkahub/ui/pages/imggen/ImgGenPage.kt
app/src/main/java/me/rerere/rikkahub/ui/pages/setting/SettingPreferencesUIPage.kt
app/src/main/java/me/rerere/rikkahub/ui/pages/setting/SettingProviderDetailPage.kt
app/src/main/java/me/rerere/rikkahub/ui/pages/setting/SettingProviderPage.kt
app/src/main/java/me/rerere/rikkahub/ui/pages/webview/WebViewPage.kt
app/src/main/java/me/rerere/rikkahub/utils/TimeUtil.kt
app/src/main/java/me/rerere/rikkahub/utils/UpdateChecker.kt
app/src/main/res/values-ru/strings.xml
app/src/main/res/values/strings.xml
gradle/libs.versions.toml
ui/src/main/java/me/rerere/ui/components/Select.kt
ui/src/main/res/values-ru/strings.xml
```

</details>

## Merge output (default)

```
```
