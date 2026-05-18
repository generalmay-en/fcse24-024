package com.example.studentaccommodation.presentation.home
import androidx.lifecycle.*
import com.example.studentaccommodation.data.repository.AccommodationRepository
import kotlinx.coroutines.flow.*
import kotlinx.coroutines.launch

class HomeViewModel(private val repo: AccommodationRepository) : ViewModel() {
    private val _query = MutableStateFlow(Triple(0.0, 0.0, null as String?))

    @OptIn(kotlinx.coroutines.ExperimentalCoroutinesApi::class)
    val listings = _query.flatMapLatest { repo.filter(it.first, it.second, it.third) }.asLiveData()

    init { viewModelScope.launch { repo.seed() } }
    fun setFilter(min: Double, max: Double, loc: String?) { _query.value = Triple(min, max, loc) }
}

class HomeViewModelFactory(private val r: AccommodationRepository) : ViewModelProvider.Factory {
    override fun <T : ViewModel> create(modelClass: Class<T>) = HomeViewModel(r) as T
}
