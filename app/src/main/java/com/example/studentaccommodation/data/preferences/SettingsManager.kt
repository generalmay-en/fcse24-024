package com.example.studentaccommodation.data.preferences

import android.content.Context
import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.*
import androidx.datastore.preferences.preferencesDataStore
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map

private val Context.dataStore: DataStore<Preferences> by preferencesDataStore(name = "settings")

class SettingsManager(context: Context) {
    private val dataStore = context.dataStore

    companion object {
        val DARK_MODE = booleanPreferencesKey("dark_mode")
        val FONT_SIZE = intPreferencesKey("font_size")
        val STUDENT_ID = intPreferencesKey("student_id")
    }

    val darkModeFlow: Flow<Boolean> = dataStore.data.map { it[DARK_MODE] ?: false }
    val fontSizeFlow: Flow<Int> = dataStore.data.map { it[FONT_SIZE] ?: 16 }
    val studentIdFlow: Flow<Int?> = dataStore.data.map { it[STUDENT_ID] }

    suspend fun setDarkMode(enabled: Boolean) {
        dataStore.edit { it[DARK_MODE] = enabled }
    }

    suspend fun setFontSize(size: Int) {
        dataStore.edit { it[FONT_SIZE] = size }
    }

    suspend fun setStudentId(id: Int) {
        dataStore.edit { it[STUDENT_ID] = id }
    }
}
