
package com.example.studentaccommodation.data.repository
import com.example.studentaccommodation.data.local.*
class AccommodationRepository(private val db: AppDatabase) {
    fun filter(min: Double, max: Double, loc: String?) = db.accommodationDao().filterListings(min, max, loc)
    suspend fun getById(id: Int) = db.accommodationDao().getById(id)
    suspend fun reserve(r: Reservation, a: Accommodation) = db.reservationDao().makeReservation(r, a, db.accommodationDao())
    suspend fun seed() = SeedData.populate(db)
}
class AuthRepository(private val dao: StudentDao) {
    suspend fun login(e: String) = dao.getByEmail(e)
    suspend fun register(s: Student) = dao.insert(s)
}
