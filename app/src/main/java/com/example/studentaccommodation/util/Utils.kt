
package com.example.studentaccommodation.util
import android.util.Patterns
object ValidationUtil {
    fun isValidEmail(e: String) = e.isNotEmpty() && Patterns.EMAIL_ADDRESS.matcher(e).matches()
}
object ReceiptGenerator {
    fun generate() = "RES-${System.currentTimeMillis()}-${(1000..9999).random()}"
}
