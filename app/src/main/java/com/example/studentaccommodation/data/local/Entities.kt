
package com.example.studentaccommodation.data.local
import androidx.room.*
@Entity(tableName = "students")
data class Student(@PrimaryKey(autoGenerate = true) val uid: Int = 0, val name: String, val email: String, val password: String, val role: String = "Student")
@Entity(tableName = "accommodation")
data class Accommodation(@PrimaryKey(autoGenerate = true) val id: Int = 0, val providerId: Int, val title: String, val price: Double, val location: String, val type: String, val amenities: String, val availableDate: Long, val status: String = "Available", val imageUri: String, val deposit: Double)
@Entity(tableName = "reservations")
data class Reservation(@PrimaryKey(autoGenerate = true) val resId: Int = 0, val studentId: Int, val listingId: Int, val receiptNo: String, val reservedAt: Long)
@Entity(tableName = "saved_filters")
data class SavedFilter(@PrimaryKey val studentId: Int, val minPrice: Double, val maxPrice: Double, val location: String?, val availabilityDate: Long)
