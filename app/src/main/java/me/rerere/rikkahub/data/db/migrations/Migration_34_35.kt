package me.rerere.rikkahub.data.db.migrations

import androidx.room.migration.Migration
import androidx.sqlite.db.SupportSQLiteDatabase
import android.util.Log

private const val TAG = "Migration_34_35"

/**
 * v34 -> v35：会话表新增 `preview` 列（最后一条消息的摘要），用于 IM 模式会话列表。
 *
 * 之前 `@Database(version = 35)` 已经写好，但这条迁移和 35.json 都没跟上，
 * 结果是：装过 v34 的机器升级后 Room 找不到迁移路径直接抛异常，
 * 备份导入（restore 后按当前 schema 打开）也会同样失败。
 */
val Migration_34_35 = object : Migration(34, 35) {
    override fun migrate(db: SupportSQLiteDatabase) {
        Log.i(TAG, "migrate: 34 -> 35 (conversation preview)")
        if (!hasColumn(db, "ConversationEntity", "preview")) {
            db.execSQL(
                "ALTER TABLE `ConversationEntity` ADD COLUMN `preview` TEXT NOT NULL DEFAULT ''"
            )
        }
    }

    private fun hasColumn(db: SupportSQLiteDatabase, table: String, column: String): Boolean =
        try {
            db.query("PRAGMA table_info(`$table`)").use { cursor ->
                val nameIndex = cursor.getColumnIndex("name")
                var found = false
                if (nameIndex >= 0) {
                    while (!found && cursor.moveToNext()) {
                        found = cursor.getString(nameIndex) == column
                    }
                }
                found
            }
        } catch (t: Throwable) {
            Log.w(TAG, "hasColumn failed for $table.$column", t)
            false
        }
}
