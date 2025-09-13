package com.example.toastapp

import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import kotlin.random.Random

class SdojnakOoP : AppCompatActivity() {
    
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        
        // Generate a random message
        val messages = arrayOf(
            "Hello, World!",
            "Welcome to Android!",
            "Have a great day!",
            "Keep coding!",
            "You're awesome!"
        )
        
        val randomMessage = messages[Random.nextInt(messages.size)]
        
        // Display the toast message
        Toast.makeText(this, randomMessage, Toast.LENGTH_SHORT).show()
    }
}