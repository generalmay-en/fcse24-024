package com.example.studentaccommodation.presentation.detail
import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
import com.example.studentaccommodation.databinding.ActivityDetailBinding

class DetailActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val binding = ActivityDetailBinding.inflate(layoutInflater)
        setContentView(binding.root)
    }
}
