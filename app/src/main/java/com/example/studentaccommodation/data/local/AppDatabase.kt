
package com.example.studentaccommodation.data.local
import android.content.Context
import androidx.room.*
@Database(entities = [Student::class, Accommodation::class, Reservation::class, SavedFilter::class], version = 1, exportSchema = false)
abstract class AppDatabase : RoomDatabase() {
    abstract fun studentDao(): StudentDao
    abstract fun accommodationDao(): AccommodationDao
    abstract fun reservationDao(): ReservationDao
    abstract fun savedFilterDao(): SavedFilterDao
    companion object {
        @Volatile private var INSTANCE: AppDatabase? = null
        fun getDatabase(context: Context): AppDatabase = INSTANCE ?: synchronized(this) {
            Room.databaseBuilder(context.applicationContext, AppDatabase::class.java, "accommodation_db").build().also { INSTANCE = it }
        }
    }
}
