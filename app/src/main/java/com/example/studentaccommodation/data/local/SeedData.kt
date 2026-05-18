
package com.example.studentaccommodation.data.local
import org.mindrot.jbcrypt.BCrypt
object SeedData {
    suspend fun populate(db: AppDatabase) {
        if (db.studentDao().getByEmail("student1@bac.ac.bw") != null) return
        val students = (1..50).map { Student(name = "Student $it", email = "student$it@bac.ac.bw", password = BCrypt.hashpw("password$it", BCrypt.gensalt())) }
        db.studentDao().insertAll(students)
        val areas = listOf("Phase 2", "Block 6", "Gaborone West", "Tlokweng", "Mogoditshane", "Broadhurst")
        val listings = (1..60).map {
            val p = 2000.0 + (it * 50)
            Accommodation(providerId = 1, title = "Listing #$it", price = p, location = areas[it % areas.size], type = "Flat", amenities = "WiFi", availableDate = System.currentTimeMillis(), imageUri = "img", deposit = p)
        }
        db.accommodationDao().insertAll(listings)
    }
}
