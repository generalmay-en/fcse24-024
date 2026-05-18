import os

def write_file(path, content):
    dn = os.path.dirname(path)
    if dn:
        os.makedirs(dn, exist_ok=True)
    with open(path, 'w') as f:
        f.write(content)

# --- Gradle & Manifest ---
write_file('build.gradle', """
buildscript {
    ext.kotlin_version = '1.9.24'
    repositories { google(); mavenCentral() }
    dependencies {
        classpath 'com.android.tools.build:gradle:8.2.2'
        classpath "org.jetbrains.kotlin:kotlin-gradle-plugin:$kotlin_version"
    }
}
allprojects { repositories { google(); mavenCentral() } }
""")

write_file('app/build.gradle', """
plugins {
    id 'com.android.application'
    id 'kotlin-android'
    id 'kotlin-kapt'
}
android {
    namespace 'com.example.studentaccommodation'
    compileSdk 34
    defaultConfig {
        applicationId "com.example.studentaccommodation"
        minSdk 23
        targetSdk 34
        versionCode 1
        versionName "1.0"
    }
    buildFeatures { viewBinding true }
    compileOptions { sourceCompatibility JavaVersion.VERSION_17; targetCompatibility JavaVersion.VERSION_17 }
    kotlinOptions { jvmTarget = '17' }
}
dependencies {
    implementation 'androidx.core:core-ktx:1.12.0'
    implementation 'androidx.appcompat:appcompat:1.6.1'
    implementation 'com.google.android.material:material:1.11.0'
    implementation 'androidx.constraintlayout:constraintlayout:2.1.4'
    implementation 'androidx.navigation:navigation-fragment-ktx:2.7.7'
    implementation 'androidx.navigation:navigation-ui-ktx:2.7.7'
    implementation "androidx.room:room-runtime:2.6.1"
    implementation "androidx.room:room-ktx:2.6.1"
    kapt "androidx.room:room-compiler:2.6.1"
    implementation "androidx.datastore:datastore-preferences:1.0.0"
    implementation 'androidx.lifecycle:lifecycle-viewmodel-ktx:2.7.0'
    implementation 'androidx.lifecycle:lifecycle-livedata-ktx:2.7.0'
    implementation "androidx.work:work-runtime-ktx:2.9.0"
    implementation 'com.facebook.shimmer:shimmer:0.5.0'
    implementation 'org.mindrot:jbcrypt:0.4'
    testImplementation 'junit:junit:4.13.2'
}
""")

write_file('settings.gradle', "include ':app'")
write_file('gradle.properties', """
android.useAndroidX=true
android.enableJetifier=true
""")

write_file('app/src/main/AndroidManifest.xml', """
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
    <application
        android:label="Gaborone Student Accom"
        android:theme="@style/Theme.StudentAccommodation">
        <activity android:name=".presentation.auth.AuthActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
        <activity android:name=".presentation.MainActivity" />
        <activity android:name=".presentation.detail.DetailActivity" />
        <activity android:name=".presentation.payment.PaymentActivity" />
    </application>
</manifest>
""")

# --- Data Layer ---
write_file('app/src/main/java/com/example/studentaccommodation/data/local/Entities.kt', """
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
""")

write_file('app/src/main/java/com/example/studentaccommodation/data/local/Daos.kt', """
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
""")

write_file('app/src/main/java/com/example/studentaccommodation/data/local/AppDatabase.kt', """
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
""")

write_file('app/src/main/java/com/example/studentaccommodation/data/local/SeedData.kt', """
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
""")

# --- Repositories ---
write_file('app/src/main/java/com/example/studentaccommodation/data/repository/Repositories.kt', """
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
""")

# --- Utils ---
write_file('app/src/main/java/com/example/studentaccommodation/util/Utils.kt', """
package com.example.studentaccommodation.util
import android.util.Patterns
object ValidationUtil {
    fun isValidEmail(e: String) = e.isNotEmpty() && Patterns.EMAIL_ADDRESS.matcher(e).matches()
}
object ReceiptGenerator {
    fun generate() = "RES-${System.currentTimeMillis()}-${(1000..9999).random()}"
}
""")

# --- Presentation ---
write_file('app/src/main/java/com/example/studentaccommodation/presentation/home/HomeViewModel.kt', """
package com.example.studentaccommodation.presentation.home
import androidx.lifecycle.*
import com.example.studentaccommodation.data.repository.AccommodationRepository
import kotlinx.coroutines.flow.*
import kotlinx.coroutines.launch
class HomeViewModel(private val repo: AccommodationRepository) : ViewModel() {
    private val _query = MutableStateFlow(Triple(0.0, 0.0, null as String?))
    @androidx.lifecycle.OptIn(kotlinx.coroutines.ExperimentalCoroutinesApi::class)
    val listings = _query.flatMapLatest { repo.filter(it.first, it.second, it.third) }.asLiveData()
    init { viewModelScope.launch { repo.seed() } }
    fun setFilter(min: Double, max: Double, loc: String?) { _query.value = Triple(min, max, loc) }
}
class HomeViewModelFactory(private val r: AccommodationRepository) : ViewModelProvider.Factory {
    override fun <T : ViewModel> create(modelClass: Class<T>) = HomeViewModel(r) as T
}
""")

write_file('app/src/main/java/com/example/studentaccommodation/presentation/MainActivity.kt', """
package com.example.studentaccommodation.presentation
import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
import androidx.navigation.fragment.NavHostFragment
import androidx.navigation.ui.setupWithNavController
import com.example.studentaccommodation.R
import com.example.studentaccommodation.databinding.ActivityMainBinding
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)
        val navHost = supportFragmentManager.findFragmentById(R.id.nav_host_fragment) as NavHostFragment
        binding.bottomNav.setupWithNavController(navHost.navController)
    }
}
""")

# --- WorkManager ---
write_file('app/src/main/java/com/example/studentaccommodation/util/ListingWorker.kt', """
package com.example.studentaccommodation.util
import android.content.Context
import androidx.work.*
class ListingWorker(context: Context, params: WorkerParameters) : CoroutineWorker(context, params) {
    override suspend fun doWork(): Result {
        return Result.success()
    }
}
""")

# --- Layouts ---
write_file('app/src/main/res/layout/activity_main.xml', """
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto" android:layout_width="match_parent" android:layout_height="match_parent">
    <fragment android:id="@+id/nav_host_fragment" android:name="androidx.navigation.fragment.NavHostFragment"
        android:layout_width="0dp" android:layout_height="0dp" app:defaultNavHost="true" app:navGraph="@navigation/nav_graph"
        app:layout_constraintTop_toTopOf="parent" app:layout_constraintBottom_toTopOf="@id/bottom_nav"
        app:layout_constraintStart_toStartOf="parent" app:layout_constraintEnd_toEndOf="parent" />
    <com.google.android.material.bottomnavigation.BottomNavigationView android:id="@+id/bottom_nav"
        android:layout_width="match_parent" android:layout_height="wrap_content" app:menu="@menu/bottom_nav_menu"
        app:layout_constraintBottom_toBottomOf="parent" />
</androidx.constraintlayout.widget.ConstraintLayout>
""")

write_file('app/src/main/res/navigation/nav_graph.xml', """
<navigation xmlns:android="http://schemas.android.com/apk/res/android" xmlns:app="http://schemas.android.com/apk/res-auto"
    android:id="@+id/nav_graph" app:startDestination="@id/homeFragment">
    <fragment android:id="@+id/homeFragment" android:name="com.example.studentaccommodation.presentation.home.HomeFragment" />
    <fragment android:id="@+id/filterFragment" android:name="com.example.studentaccommodation.presentation.home.HomeFragment" />
    <fragment android:id="@+id/settingsFragment" android:name="com.example.studentaccommodation.presentation.home.HomeFragment" />
    <fragment android:id="@+id/aboutFragment" android:name="com.example.studentaccommodation.presentation.home.HomeFragment" />
</navigation>
""")

write_file('app/src/main/res/menu/bottom_nav_menu.xml', """
<menu xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:id="@+id/homeFragment" android:title="Home" android:icon="@android:drawable/ic_menu_today" />
    <item android:id="@+id/filterFragment" android:title="Filter" android:icon="@android:drawable/ic_menu_search" />
    <item android:id="@+id/settingsFragment" android:title="Settings" android:icon="@android:drawable/ic_menu_preferences" />
    <item android:id="@+id/aboutFragment" android:title="About" android:icon="@android:drawable/ic_menu_info_details" />
</menu>
""")

# HomeFragment
write_file('app/src/main/java/com/example/studentaccommodation/presentation/home/HomeFragment.kt', """
package com.example.studentaccommodation.presentation.home
import android.os.Bundle
import android.view.*
import androidx.fragment.app.Fragment
class HomeFragment : Fragment() {
    override fun onCreateView(i: LayoutInflater, c: ViewGroup?, s: Bundle?): View? {
        return View(context)
    }
}
""")

# Activities
write_file('app/src/main/java/com/example/studentaccommodation/presentation/auth/AuthActivity.kt', """
package com.example.studentaccommodation.presentation.auth
import androidx.appcompat.app.AppCompatActivity
class AuthActivity : AppCompatActivity()
""")
write_file('app/src/main/java/com/example/studentaccommodation/presentation/detail/DetailActivity.kt', """
package com.example.studentaccommodation.presentation.detail
import androidx.appcompat.app.AppCompatActivity
class DetailActivity : AppCompatActivity()
""")
write_file('app/src/main/java/com/example/studentaccommodation/presentation/payment/PaymentActivity.kt', """
package com.example.studentaccommodation.presentation.payment
import androidx.appcompat.app.AppCompatActivity
class PaymentActivity : AppCompatActivity()
""")

# Resources
write_file('app/src/main/res/values/strings.xml', '<resources><string name="app_name">Student Accommodation</string></resources>')
write_file('app/src/main/res/values/colors.xml', '<resources><color name="purple_500">#FF6200EE</color></resources>')
write_file('app/src/main/res/values/themes.xml', '<resources><style name="Theme.StudentAccommodation" parent="Theme.Material3.DayNight.NoActionBar"/></resources>')

print("Wrap up project files written.")
