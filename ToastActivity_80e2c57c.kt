package com.example.toastapp

import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.appcompat.widget.AppCompatButton

class ToastActivity : AppCompatActivity() {
    
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        
        // Creating a button to trigger the toast
        val button = AppCompatButton(this).apply {
            text = "Show Toast"
            setOnClickListener {
                // Displaying the toast message
                Toast.makeText(
                    this@ToastActivity,
                    "Hello from Kotlin Android Activity!",
                    Toast.LENGTH_SHORT
                ).show()
            }
        }
        
        setContentView(button)
    }
}