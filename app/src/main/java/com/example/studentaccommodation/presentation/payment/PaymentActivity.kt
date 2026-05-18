package com.example.studentaccommodation.presentation.payment
import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
import com.example.studentaccommodation.databinding.ActivityPaymentBinding

class PaymentActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val binding = ActivityPaymentBinding.inflate(layoutInflater)
        setContentView(binding.root)
    }
}
