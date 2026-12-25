package org.pony.habitat

import android.hardware.Sensor
import android.hardware.SensorEvent
import android.hardware.SensorManager
import org.json.JSONArray
import org.json.JSONObject

// Call inside onSensorChanged for TYPE_GAME_ROTATION_VECTOR. No network or storage.
fun rotation(event: SensorEvent): String {
    require(event.sensor.type == Sensor.TYPE_GAME_ROTATION_VECTOR)
    val q = FloatArray(4)
    SensorManager.getQuaternionFromVector(q, event.values)
    return JSONObject().put("clock", "android.elapsedRealtimeNanos")
        .put("ns", event.timestamp).put("wxyz", JSONArray(q.toList())).toString()
}
