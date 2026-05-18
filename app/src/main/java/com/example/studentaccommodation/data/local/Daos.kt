
package com.example.studentaccommodation.data.local
import androidx.room.*
import kotlinx.coroutines.flow.Flow
@Dao
interface StudentDao {
    @Query("SELECT * FROM students WHERE email = :email LIMIT 1") suspend fun getByEmail(email: String): Student?
    @Insert suspend fun insert(student: Student): Long
    @Insert suspend fun insertAll(students: List<Student>)
}
@Dao
interface AccommodationDao {
    @Query("SELECT * FROM accommodation WHERE (:minPrice = 0.0 OR price >= :minPrice) AND (:maxPrice = 0.0 OR price <= :maxPrice) AND (:loc IS NULL OR location = :loc) AND status = 'Available'")
    fun filterListings(minPrice: Double, maxPrice: Double, loc: String?): Flow<List<Accommodation>>
    @Query("SELECT * FROM accommodation WHERE id = :id") suspend fun getById(id: Int): Accommodation?
    @Update suspend fun update(accommodation: Accommodation)
    @Insert suspend fun insertAll(listings: List<Accommodation>)
    @Query("SELECT * FROM accommodation WHERE status = 'Available'") suspend fun getAllForWorker(): List<Accommodation>
}
@Dao
interface ReservationDao {
    @Insert suspend fun insert(reservation: Reservation)
    @Transaction suspend fun makeReservation(res: Reservation, acc: Accommodation, dao: AccommodationDao) {
        dao.update(acc.copy(status = "Reserved"))
        insert(res)
    }
}
@Dao
interface SavedFilterDao {
    @Query("SELECT * FROM saved_filters WHERE studentId = :sid") suspend fun getForStudent(sid: Int): SavedFilter?
    @Insert(onConflict = OnConflictStrategy.REPLACE) suspend fun save(f: SavedFilter)
}
