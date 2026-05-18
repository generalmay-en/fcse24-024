import os

def write_file(path, content):
    dn = os.path.dirname(path)
    if dn:
        os.makedirs(dn, exist_ok=True)
    with open(path, 'w') as f:
        f.write(content)

# --- ViewModels ---

write_file('app/src/main/java/com/example/studentaccommodation/presentation/auth/AuthViewModel.kt', """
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
""")

write_file('app/src/main/java/com/example/studentaccommodation/presentation/detail/DetailViewModel.kt', """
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
""")

write_file('app/src/main/java/com/example/studentaccommodation/presentation/payment/PaymentViewModel.kt', """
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
""")

# --- Fragments & Activities ---

write_file('app/src/main/java/com/example/studentaccommodation/presentation/auth/LoginFragment.kt', """
package com.example.studentaccommodation.presentation.auth
import android.os.Bundle
import android.view.*
import androidx.fragment.app.Fragment
import com.example.studentaccommodation.databinding.FragmentLoginBinding

class LoginFragment : Fragment() {
    private var _binding: FragmentLoginBinding? = null
    private val binding get() = _binding!!

    override fun onCreateView(inflater: LayoutInflater, container: ViewGroup?, savedInstanceState: Bundle?): View {
        _binding = FragmentLoginBinding.inflate(inflater, container, false)
        return binding.root
    }

    override fun onDestroyView() {
        super.onDestroyView()
        _binding = null
    }
}
""")

write_file('app/src/main/java/com/example/studentaccommodation/presentation/auth/RegisterFragment.kt', """
package com.example.studentaccommodation.presentation.auth
import android.os.Bundle
import android.view.*
import androidx.fragment.app.Fragment
import com.example.studentaccommodation.databinding.FragmentRegisterBinding

class RegisterFragment : Fragment() {
    private var _binding: FragmentRegisterBinding? = null
    private val binding get() = _binding!!

    override fun onCreateView(inflater: LayoutInflater, container: ViewGroup?, savedInstanceState: Bundle?): View {
        _binding = FragmentRegisterBinding.inflate(inflater, container, false)
        return binding.root
    }

    override fun onDestroyView() {
        super.onDestroyView()
        _binding = null
    }
}
""")

write_file('app/src/main/java/com/example/studentaccommodation/presentation/settings/SettingsFragment.kt', """
package com.example.studentaccommodation.presentation.settings
import android.os.Bundle
import android.view.*
import androidx.fragment.app.Fragment
import com.example.studentaccommodation.databinding.FragmentSettingsBinding

class SettingsFragment : Fragment() {
    private var _binding: FragmentSettingsBinding? = null
    private val binding get() = _binding!!

    override fun onCreateView(inflater: LayoutInflater, container: ViewGroup?, savedInstanceState: Bundle?): View {
        _binding = FragmentSettingsBinding.inflate(inflater, container, false)
        return binding.root
    }

    override fun onDestroyView() {
        super.onDestroyView()
        _binding = null
    }
}
""")

write_file('app/src/main/java/com/example/studentaccommodation/presentation/about/AboutFragment.kt', """
package com.example.studentaccommodation.presentation.about
import android.os.Bundle
import android.view.*
import androidx.fragment.app.Fragment
import com.example.studentaccommodation.databinding.FragmentAboutBinding

class AboutFragment : Fragment() {
    private var _binding: FragmentAboutBinding? = null
    private val binding get() = _binding!!

    override fun onCreateView(inflater: LayoutInflater, container: ViewGroup?, savedInstanceState: Bundle?): View {
        _binding = FragmentAboutBinding.inflate(inflater, container, false)
        return binding.root
    }

    override fun onDestroyView() {
        super.onDestroyView()
        _binding = null
    }
}
""")

# Update AuthActivity to hold Tabs
write_file('app/src/main/java/com/example/studentaccommodation/presentation/auth/AuthActivity.kt', """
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
""")

# --- Layouts ---

write_file('app/src/main/res/layout/fragment_login.xml', """
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent" android:layout_height="match_parent"
    android:orientation="vertical" android:padding="16dp">
    <com.google.android.material.textfield.TextInputLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:hint="Email">
        <com.google.android.material.textfield.TextInputEditText android:id="@+id/etEmail" android:layout_width="match_parent" android:layout_height="wrap_content" android:inputType="textEmailAddress"/>
    </com.google.android.material.textfield.TextInputLayout>
    <com.google.android.material.textfield.TextInputLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:hint="Password">
        <com.google.android.material.textfield.TextInputEditText android:id="@+id/etPassword" android:layout_width="match_parent" android:layout_height="wrap_content" android:inputType="textPassword"/>
    </com.google.android.material.textfield.TextInputLayout>
    <Button android:id="@+id/btnLogin" android:layout_width="match_parent" android:layout_height="wrap_content" android:text="Login" android:layout_marginTop="16dp"/>
</LinearLayout>
""")

write_file('app/src/main/res/layout/fragment_register.xml', """
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent" android:layout_height="match_parent"
    android:orientation="vertical" android:padding="16dp">
    <com.google.android.material.textfield.TextInputLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:hint="Name">
        <com.google.android.material.textfield.TextInputEditText android:id="@+id/etName" android:layout_width="match_parent" android:layout_height="wrap_content"/>
    </com.google.android.material.textfield.TextInputLayout>
    <com.google.android.material.textfield.TextInputLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:hint="Email">
        <com.google.android.material.textfield.TextInputEditText android:id="@+id/etEmail" android:layout_width="match_parent" android:layout_height="wrap_content" android:inputType="textEmailAddress"/>
    </com.google.android.material.textfield.TextInputLayout>
    <com.google.android.material.textfield.TextInputLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:hint="Password">
        <com.google.android.material.textfield.TextInputEditText android:id="@+id/etPassword" android:layout_width="match_parent" android:layout_height="wrap_content" android:inputType="textPassword"/>
    </com.google.android.material.textfield.TextInputLayout>
    <Button android:id="@+id/btnRegister" android:layout_width="match_parent" android:layout_height="wrap_content" android:text="Register" android:layout_marginTop="16dp"/>
</LinearLayout>
""")

write_file('app/src/main/res/layout/fragment_settings.xml', """
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent" android:layout_height="match_parent" android:padding="16dp">
    <LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:orientation="vertical">
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Appearance" android:textAppearance="?attr/textAppearanceTitleLarge"/>
        <com.google.android.material.switchmaterial.SwitchMaterial android:id="@+id/switchDarkMode" android:layout_width="match_parent" android:layout_height="wrap_content" android:text="Dark Mode"/>
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Font Size" android:layout_marginTop="16dp"/>
        <com.google.android.material.slider.Slider android:id="@+id/sliderFont" android:layout_width="match_parent" android:layout_height="wrap_content" android:valueFrom="12" android:valueTo="24" android:stepSize="2"/>
    </LinearLayout>
</ScrollView>
""")

write_file('app/src/main/res/layout/fragment_about.xml', """
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent" android:layout_height="match_parent"
    android:orientation="vertical" android:padding="16dp" android:gravity="center_horizontal">
    <ImageView android:layout_width="100dp" android:layout_height="100dp" android:src="@android:drawable/ic_menu_info_details"/>
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Gaborone Student Accom" android:textAppearance="?attr/textAppearanceHeadlineMedium" android:layout_marginTop="16dp"/>
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Version 1.0.0" android:textAppearance="?attr/textAppearanceBodyMedium"/>
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Developed for CSE201" android:layout_marginTop="24dp"/>
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="BAC - Year 2"/>
</LinearLayout>
""")

print("Presentation components implemented.")
