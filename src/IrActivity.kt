package com.linuxliilx.ir

import android.content.Context
import android.hardware.ConsumerIrManager
import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
import android.widget.Button
import android.widget.EditText

class IrActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val ir = getSystemService(Context.CONSUMER_IR_SERVICE) as ConsumerIrManager
        if (!ir.hasIrEmitter()) { finish(); return }
        val et = EditText(this); val btn = Button(this).apply { text = "send" }
        btn.setOnClickListener {
            val code = et.text.toString().toInt()
            ir.transmit(38000, intArrayOf(code, 500, code, 500))
        }
        setContentView(et)
    }
}