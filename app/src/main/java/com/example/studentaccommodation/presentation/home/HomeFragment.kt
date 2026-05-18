package com.example.studentaccommodation.presentation.home
import android.content.Intent
import android.os.Bundle
import android.view.*
import androidx.fragment.app.Fragment
import androidx.fragment.app.viewModels
import androidx.recyclerview.widget.LinearLayoutManager
import com.example.studentaccommodation.data.local.AppDatabase
import com.example.studentaccommodation.data.repository.AccommodationRepository
import com.example.studentaccommodation.databinding.FragmentHomeBinding
import com.example.studentaccommodation.presentation.detail.DetailActivity

class HomeFragment : Fragment() {
    private var _binding: FragmentHomeBinding? = null
    private val binding get() = _binding!!
    private val viewModel: HomeViewModel by viewModels {
        HomeViewModelFactory(AccommodationRepository(AppDatabase.getDatabase(requireContext())))
    }

    override fun onCreateView(inflater: LayoutInflater, container: ViewGroup?, savedInstanceState: Bundle?): View {
        _binding = FragmentHomeBinding.inflate(inflater, container, false)
        val adapter = ListingAdapter { listing ->
            val intent = Intent(requireContext(), DetailActivity::class.java).apply {
                putExtra("LISTING_ID", listing.id)
            }
            startActivity(intent)
        }
        binding.rvListings.adapter = adapter
        binding.rvListings.layoutManager = LinearLayoutManager(context)
        viewModel.listings.observe(viewLifecycleOwner) { adapter.submitList(it) }
        return binding.root
    }
}
