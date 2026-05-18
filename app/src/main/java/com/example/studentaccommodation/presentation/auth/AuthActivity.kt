
package com.example.studentaccommodation.presentation.auth
import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
import com.example.studentaccommodation.databinding.ActivityAuthBinding

class AuthActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val binding = ActivityAuthBinding.inflate(layoutInflater)
        setContentView(binding.root)
        // Setup ViewPager/Tabs here
    }
}
