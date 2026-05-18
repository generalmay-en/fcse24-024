
package com.example.studentaccommodation.presentation.detail

import androidx.lifecycle.*
import com.example.studentaccommodation.data.local.Accommodation
import com.example.studentaccommodation.data.repository.AccommodationRepository
import kotlinx.coroutines.launch

class DetailViewModel(private val repository: AccommodationRepository) : ViewModel() {
    private val _listing = MutableLiveData<Accommodation>()
    val listing: LiveData<Accommodation> = _listing

    fun loadListing(id: Int) {
        viewModelScope.launch {
            repository.getById(id)?.let { _listing.value = it }
        }
    }
}

class DetailViewModelFactory(private val r: AccommodationRepository) : ViewModelProvider.Factory {
    override fun <T : ViewModel> create(modelClass: Class<T>) = DetailViewModel(r) as T
}
