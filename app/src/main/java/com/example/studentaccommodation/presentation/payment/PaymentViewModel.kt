
package com.example.studentaccommodation.presentation.payment

import androidx.lifecycle.*
import com.example.studentaccommodation.data.local.*
import com.example.studentaccommodation.data.repository.AccommodationRepository
import com.example.studentaccommodation.util.ReceiptGenerator
import kotlinx.coroutines.launch

class PaymentViewModel(private val repository: AccommodationRepository) : ViewModel() {
    private val _paymentState = MutableLiveData<PaymentState>()
    val paymentState: LiveData<PaymentState> = _paymentState

    fun processPayment(studentId: Int, listingId: Int) {
        viewModelScope.launch {
            val listing = repository.getById(listingId)
            if (listing != null && listing.status == "Available") {
                val receipt = ReceiptGenerator.generate()
                val reservation = Reservation(
                    studentId = studentId,
                    listingId = listingId,
                    receiptNo = receipt,
                    reservedAt = System.currentTimeMillis()
                )
                repository.reserve(reservation, listing)
                _paymentState.value = PaymentState.Success(receipt)
            } else {
                _paymentState.value = PaymentState.Error("Listing no longer available")
            }
        }
    }

    sealed class PaymentState {
        data class Success(val receipt: String) : PaymentState()
        data class Error(val message: String) : PaymentState()
    }
}

class PaymentViewModelFactory(private val r: AccommodationRepository) : ViewModelProvider.Factory {
    override fun <T : ViewModel> create(modelClass: Class<T>) = PaymentViewModel(r) as T
}
