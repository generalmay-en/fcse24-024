
package com.example.studentaccommodation.presentation.auth

import androidx.lifecycle.*
import com.example.studentaccommodation.data.local.Student
import com.example.studentaccommodation.data.repository.AuthRepository
import com.example.studentaccommodation.util.ValidationUtil
import kotlinx.coroutines.launch
import org.mindrot.jbcrypt.BCrypt

class AuthViewModel(private val repository: AuthRepository) : ViewModel() {
    private val _authState = MutableLiveData<AuthState>()
    val authState: LiveData<AuthState> = _authState

    fun login(email: String, pass: String) {
        viewModelScope.launch {
            val student = repository.login(email)
            if (student != null && BCrypt.checkpw(pass, student.password)) {
                _authState.value = AuthState.Success(student)
            } else {
                _authState.value = AuthState.Error("Invalid credentials")
            }
        }
    }

    fun register(name: String, email: String, pass: String) {
        if (!ValidationUtil.isValidEmail(email)) {
            _authState.value = AuthState.Error("Invalid email")
            return
        }
        viewModelScope.launch {
            val hashed = BCrypt.hashpw(pass, BCrypt.gensalt())
            repository.register(Student(name = name, email = email, password = hashed))
            _authState.value = AuthState.Registered
        }
    }

    sealed class AuthState {
        object Registered : AuthState()
        data class Success(val student: Student) : AuthState()
        data class Error(val message: String) : AuthState()
    }
}

class AuthViewModelFactory(private val r: AuthRepository) : ViewModelProvider.Factory {
    override fun <T : ViewModel> create(modelClass: Class<T>) = AuthViewModel(r) as T
}
