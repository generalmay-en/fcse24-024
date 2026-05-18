
package com.example.studentaccommodation.presentation.detail
import android.content.Intent
import android.os.Bundle
import androidx.activity.viewModels
import androidx.appcompat.app.AppCompatActivity
import com.example.studentaccommodation.data.local.AppDatabase
import com.example.studentaccommodation.data.repository.AccommodationRepository
import com.example.studentaccommodation.databinding.ActivityDetailBinding
import com.example.studentaccommodation.presentation.payment.PaymentActivity

class DetailActivity : AppCompatActivity() {
    private val viewModel: DetailViewModel by viewModels {
        DetailViewModelFactory(AccommodationRepository(AppDatabase.getDatabase(this)))
    }
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val binding = ActivityDetailBinding.inflate(layoutInflater)
        setContentView(binding.root)
        val id = intent.getIntExtra("LISTING_ID", -1)
        viewModel.loadListing(id)
        viewModel.listing.observe(this) { listing ->
            binding.tvDetailTitle.text = listing.title
            binding.tvDetailPrice.text = "BWP ${listing.price}"
            binding.tvDetailLocation.text = listing.location
            binding.tvDetailAmenities.text = listing.amenities
            binding.btnBookNow.setOnClickListener {
                startActivity(Intent(this, PaymentActivity::class.java).putExtra("LISTING_ID", listing.id))
            }
        }
    }
}
