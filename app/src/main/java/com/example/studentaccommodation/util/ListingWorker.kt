package com.example.studentaccommodation.util

import android.app.*
import android.content.Context
import android.os.Build
import androidx.core.app.NotificationCompat
import androidx.work.*
import com.example.studentaccommodation.R
import com.example.studentaccommodation.data.local.AppDatabase
import kotlinx.coroutines.flow.first

class ListingWorker(val context: Context, params: WorkerParameters) : CoroutineWorker(context, params) {
    override suspend fun doWork(): Result {
        val db = AppDatabase.getDatabase(context)
        // In a real app, we'd fetch the current studentId from DataStore
        // and check if any new listings match their SavedFilter.
        // For this demo, we'll just check if any 'Available' listings exist.

        val listings = db.accommodationDao().getAllForWorker() // Need to add this DAO method
        if (listings.isNotEmpty()) {
            showNotification("New Listings Found!", "There are ${listings.size} accommodations matching your criteria.")
        }

        return Result.success()
    }

    private fun showNotification(title: String, message: String) {
        val channelId = "listings_channel"
        val manager = context.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val channel = NotificationChannel(channelId, "New Listings", NotificationManager.IMPORTANCE_DEFAULT)
            manager.createNotificationChannel(channel)
        }

        val notification = NotificationCompat.Builder(context, channelId)
            .setSmallIcon(android.R.drawable.ic_dialog_info)
            .setContentTitle(title)
            .setContentText(message)
            .build()

        manager.notify(1, notification)
    }
}
