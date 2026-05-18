
package com.example.studentaccommodation.presentation.payment
import android.os.Bundle
import android.view.View
import android.widget.Toast
import androidx.activity.viewModels
import androidx.appcompat.app.AppCompatActivity
import com.example.studentaccommodation.data.local.AppDatabase
import com.example.studentaccommodation.data.repository.AccommodationRepository
import com.example.studentaccommodation.databinding.ActivityPaymentBinding

class PaymentActivity : AppCompatActivity() {
    private val viewModel: PaymentViewModel by viewModels {
        PaymentViewModelFactory(AccommodationRepository(AppDatabase.getDatabase(this)))
    }
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val binding = ActivityPaymentBinding.inflate(layoutInflater)
        setContentView(binding.root)
        val listingId = intent.getIntExtra("LISTING_ID", -1)
        binding.btnNext1.setOnClickListener {
            binding.step1.visibility = View.GONE
            binding.step2.visibility = View.VISIBLE
        }
        binding.btnConfirmPayment.setOnClickListener {
            viewModel.processPayment(1, listingId) // Dummy studentId 1
        }
        viewModel.paymentState.observe(this) { state ->
            when(state) {
                is PaymentViewModel.PaymentState.Success -> {
                    Toast.makeText(this, "Success! Receipt: ${state.receipt}", Toast.LENGTH_LONG).show()
                    finish()
                }
                is PaymentViewModel.PaymentState.Error -> Toast.makeText(this, state.message, Toast.LENGTH_SHORT).show()
            }
        }
    }
}
